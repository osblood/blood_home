#!/usr/bin/env python3
"""Live Step 2 E2E integration test for Foundry HFlow sync (blood_code/blood_home#8).

Tests:
  A) Planner <-> Foundry native RPC round-trip:
     - Create project in live blood_planner
     - Create repo in live blood_foundry
     - Push via project_foundry_push (default planner/<slug>.hflow on trunk)
     - Verify via blood_foundry repo_read_file
     - Pull via project_foundry_pull with a new name and verify snapshot parity
  B) Office .docx + lossless PNG <-> Foundry bundle:
     - Build a minimal valid .docx containing a real PNG image
     - Run `hoffice FILE --flow <dir>` producing .hflow + assets/*.png
     - Commit all bundle files to live blood_foundry via repo_write_file (utf-8 / base64)
     - List via repo_find_files and read back via repo_read_file_b64
     - Verify exact SHA-256 parity for both .hflow and lossless .png bytes

Cleans up all test_ projects, test_step2_hflow repo, and ~/hero/var/tmp/test_step2_hflow on exit.
"""

from __future__ import annotations

import base64
import hashlib
import json
import os
import shutil
import struct
import subprocess
import sys
import urllib.error
import urllib.request
import zipfile
import zlib
from pathlib import Path

ROUTER_URL = os.environ.get("HERO_ROUTER_URL", "http://127.0.0.1:9988")
PLANNER_PROJECT_RPC = f"{ROUTER_URL}/local/blood_planner/api/project/rpc"
PLANNER_PLAN_RPC = f"{ROUTER_URL}/local/blood_planner/api/plan/rpc"
FOUNDRY_SERVER_RPC = f"{ROUTER_URL}/local/blood_foundry/api/server/rpc"
FOUNDRY_REPO_RPC = f"{ROUTER_URL}/local/blood_foundry/api/repo/rpc"

HOFFICE_BIN = Path(os.environ.get("HOFFICE_BIN", str(Path.home() / "hero" / "bin" / "hoffice")))
WORK_DIR = Path.home() / "hero" / "var" / "tmp" / "test_step2_hflow"

TEST_REPO = "test_step2_hflow"
TEST_PROJECT = "test_step2_plan"
TEST_PROJECT_PULLED = "test_step2_plan_pulled"


def rpc_call(url: str, method: str, params: dict) -> object:
    payload = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} calling {method} at {url}: {detail}") from exc
    if "error" in body and body["error"] is not None:
        raise RuntimeError(f"RPC error from {method}: {json.dumps(body['error'])}")
    return body.get("result")


def make_png_4x4() -> bytes:
    """Create a valid 4x4 RGBA PNG using only stdlib zlib/struct."""
    width, height = 4, 4
    rows = []
    for y in range(height):
        row = bytearray([0])  # filter type 0
        for x in range(width):
            r = (x * 70 + 20) & 0xFF
            g = (y * 70 + 40) & 0xFF
            b = ((x + y) * 35 + 60) & 0xFF
            a = 255
            row.extend([r, g, b, a])
        rows.append(bytes(row))
    raw = b"".join(rows)

    def chunk(tag: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(tag + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    idat = zlib.compress(raw, level=9)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b"")


def write_minimal_docx_with_png(docx_path: Path, png_bytes: bytes) -> None:
    content_types = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Default Extension="png" ContentType="image/png"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
</Types>
"""
    root_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>
"""
    doc_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/image1.png"/>
</Relationships>
"""
    document_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
            xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
            xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
            xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
            xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">
  <w:body>
    <w:p>
      <w:r>
        <w:t>Step 2 Office to Foundry lossless image test</w:t>
      </w:r>
    </w:p>
    <w:p>
      <w:r>
        <w:drawing>
          <wp:inline distT="0" distB="0" distL="0" distR="0">
            <wp:extent cx="914400" cy="914400"/>
            <wp:docPr id="1" name="Picture 1"/>
            <a:graphic>
              <a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">
                <pic:pic>
                  <pic:nvPicPr>
                    <pic:cNvPr id="1" name="image1.png"/>
                    <pic:cNvPicPr/>
                  </pic:nvPicPr>
                  <pic:blipFill>
                    <a:blip r:embed="rId1"/>
                    <a:stretch><a:fillRect/></a:stretch>
                  </pic:blipFill>
                  <pic:spPr>
                    <a:xfrm><a:off x="0" y="0"/><a:ext cx="914400" cy="914400"/></a:xfrm>
                    <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
                  </pic:spPr>
                </pic:pic>
              </a:graphicData>
            </a:graphic>
          </wp:inline>
        </w:drawing>
      </w:r>
    </w:p>
    <w:sectPr/>
  </w:body>
</w:document>
"""
    with zipfile.ZipFile(docx_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types)
        zf.writestr("_rels/.rels", root_rels)
        zf.writestr("word/_rels/document.xml.rels", doc_rels)
        zf.writestr("word/document.xml", document_xml)
        zf.writestr("word/media/image1.png", png_bytes)


def cleanup_leftovers() -> None:
    try:
        projects = rpc_call(PLANNER_PROJECT_RPC, "project_list", {}) or []
        for proj in projects:
            if proj.get("name") in (TEST_PROJECT, TEST_PROJECT_PULLED) and proj.get("sid"):
                rpc_call(PLANNER_PROJECT_RPC, "project_remove", {"project_sid": proj["sid"]})
    except Exception:
        pass

    try:
        repos = rpc_call(FOUNDRY_SERVER_RPC, "server_list_repositories", {}) or []
        for repo in repos:
            if repo.get("name") == TEST_REPO:
                rpc_call(FOUNDRY_SERVER_RPC, "server_delete_repository", {"repo_name": TEST_REPO})
    except Exception:
        pass

    if WORK_DIR.exists():
        shutil.rmtree(WORK_DIR, ignore_errors=True)


def test_a_planner_foundry_roundtrip(created_sids: list[str]) -> None:
    print("[Test A] Creating project in live blood_planner...")
    created = rpc_call(
        PLANNER_PROJECT_RPC,
        "project_create",
        {
            "req": {
                "name": TEST_PROJECT,
                "description": "Step 2 Foundry HFlow sync E2E",
                "currency": "EUR",
                "lead": {
                    "name": "Ada",
                    "about": "Lead",
                    "email": "ada@example.invalid",
                    "pubkey": "",
                },
                "from_template": "",
            }
        },
    )
    orig_sid = created["sid"]
    created_sids.append(orig_sid)

    # Add a milestone to make snapshot verification meaningful.
    rpc_call(
        PLANNER_PLAN_RPC,
        "milestone_set",
        {
            "data": {
                "project_sid": orig_sid,
                "code": "M1",
                "title": "Sync HFlow via Foundry",
                "owner_sid": "",
                "state": "planned",
            }
        },
    )
    orig_export = json.loads(rpc_call(PLANNER_PROJECT_RPC, "project_export", {"project_sid": orig_sid}))

    print("[Test A] Calling project_foundry_push...")
    push_res = rpc_call(
        PLANNER_PROJECT_RPC,
        "project_foundry_push",
        {
            "req": {
                "project_sid": orig_sid,
                "repo_name": TEST_REPO,
                "path": "",
                "branch": "",
            }
        },
    )
    expected_path = f"planner/{TEST_PROJECT}.hflow"
    assert push_res["repo_name"] == TEST_REPO, push_res
    assert push_res["branch"] == "trunk", push_res
    assert push_res["path"] == expected_path, push_res
    assert push_res["commit"], f"missing commit hash: {push_res}"
    assert push_res["size"] > 0, push_res

    print(f"[Test A] Verifying {expected_path} in blood_foundry via repo_read_file...")
    read_res = rpc_call(
        FOUNDRY_REPO_RPC,
        "repo_read_file",
        {
            "req": {
                "repo_name": TEST_REPO,
                "branch": "trunk",
                "path": expected_path,
            }
        },
    )
    assert read_res["encoding"] == "utf-8", read_res
    flow_text = read_res["content"]
    assert f'flow {TEST_PROJECT} "{TEST_PROJECT}"' in flow_text, "missing flow header"
    assert "hero_planner.project.project_import(req={json=snapshot, name=name})" in flow_text

    print("[Test A] Calling project_foundry_pull with new name...")
    pulled = rpc_call(
        PLANNER_PROJECT_RPC,
        "project_foundry_pull",
        {
            "req": {
                "repo_name": TEST_REPO,
                "path": expected_path,
                "branch": "trunk",
                "name": TEST_PROJECT_PULLED,
            }
        },
    )
    pulled_sid = pulled["sid"]
    created_sids.append(pulled_sid)
    assert pulled_sid != orig_sid
    assert pulled["name"] == TEST_PROJECT_PULLED
    assert pulled["description"] == "Step 2 Foundry HFlow sync E2E"

    pulled_export = json.loads(rpc_call(PLANNER_PROJECT_RPC, "project_export", {"project_sid": pulled_sid}))
    assert len(pulled_export["members"]) == len(orig_export["members"]) == 1
    assert len(pulled_export["boards"]) == len(orig_export["boards"]) == 1
    assert len(pulled_export["milestones"]) == len(orig_export["milestones"]) == 1
    assert pulled_export["milestones"][0]["title"] == "Sync HFlow via Foundry"
    assert pulled_export["milestones"][0]["code"] == "M1"

    print("[Test A] Cleaning up both test projects...")
    for sid in list(created_sids):
        rpc_call(PLANNER_PROJECT_RPC, "project_remove", {"project_sid": sid})
        created_sids.remove(sid)
    print("[Test A] PASSED")


def test_b_office_docx_png_foundry_bundle() -> None:
    if not HOFFICE_BIN.is_file():
        raise RuntimeError(f"hoffice binary not found at {HOFFICE_BIN}")

    WORK_DIR.mkdir(parents=True, exist_ok=True)
    png_bytes = make_png_4x4()
    orig_png_sha = hashlib.sha256(png_bytes).hexdigest()

    docx_path = WORK_DIR / "sample.docx"
    write_minimal_docx_with_png(docx_path, png_bytes)

    bundle_dir = WORK_DIR / "bundle"
    print(f"[Test B] Running {HOFFICE_BIN} {docx_path} --flow {bundle_dir}...")
    proc = subprocess.run(
        [str(HOFFICE_BIN), str(docx_path), "--flow", str(bundle_dir)],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"hoffice --flow failed ({proc.returncode}): {proc.stdout}\n{proc.stderr}")

    local_files: dict[str, bytes] = {}
    for p in sorted(bundle_dir.rglob("*")):
        if p.is_file():
            rel = p.relative_to(bundle_dir).as_posix()
            local_files[rel] = p.read_bytes()

    hflow_keys = [k for k in local_files if k.endswith(".hflow")]
    png_keys = [k for k in local_files if k.startswith("assets/") and k.endswith(".png")]
    assert len(hflow_keys) == 1, f"expected 1 .hflow file, got {list(local_files)}"
    assert len(png_keys) >= 1, f"expected assets/*.png, got {list(local_files)}"

    # Verify hoffice emitted lossless PNG matching the input PNG bytes.
    emitted_png_sha = hashlib.sha256(local_files[png_keys[0]]).hexdigest()
    assert emitted_png_sha == orig_png_sha, (
        f"hoffice PNG mismatch: orig={orig_png_sha} emitted={emitted_png_sha}"
    )

    print(f"[Test B] Committing {len(local_files)} bundle files to blood_foundry...")
    prefix = "office_bundle"
    for rel, raw in local_files.items():
        remote_path = f"{prefix}/{rel}"
        if rel.endswith(".png"):
            encoding = "base64"
            content = base64.b64encode(raw).decode("ascii")
        else:
            encoding = "utf-8"
            content = raw.decode("utf-8")
        wr = rpc_call(
            FOUNDRY_REPO_RPC,
            "repo_write_file",
            {
                "req": {
                    "repo_name": TEST_REPO,
                    "branch": "trunk",
                    "path": remote_path,
                    "content": content,
                    "encoding": encoding,
                }
            },
        )
        assert wr["size"] == len(raw), f"size mismatch for {remote_path}: {wr}"

    print("[Test B] Listing and pulling bundle back via repo_find_files + repo_read_file_b64...")
    found = rpc_call(
        FOUNDRY_REPO_RPC,
        "repo_find_files",
        {
            "req": {
                "repo_name": TEST_REPO,
                "branch": "trunk",
                "pattern": "*",
                "max_depth": 0,
                "directory": prefix,
            }
        },
    )
    found_paths = {f["path"] for f in found["files"]}
    expected_paths = {f"{prefix}/{rel}" for rel in local_files}
    assert expected_paths.issubset(found_paths), f"missing files in repo_find_files: {expected_paths - found_paths}"

    for rel, orig_raw in local_files.items():
        remote_path = f"{prefix}/{rel}"
        b64_res = rpc_call(
            FOUNDRY_REPO_RPC,
            "repo_read_file_b64",
            {
                "req": {
                    "repo_name": TEST_REPO,
                    "revision": "trunk",
                    "path": remote_path,
                }
            },
        )
        pulled_raw = base64.b64decode(b64_res["content"])
        orig_sha = hashlib.sha256(orig_raw).hexdigest()
        pulled_sha = hashlib.sha256(pulled_raw).hexdigest()
        assert b64_res["sha256"] == orig_sha, f"server sha256 mismatch for {remote_path}"
        assert pulled_sha == orig_sha, f"decoded sha256 mismatch for {remote_path}"
        assert pulled_raw == orig_raw

    print(
        f"[Test B] PASSED (hflow={hflow_keys[0]}, png={png_keys[0]}, "
        f"png_sha256={orig_png_sha[:16]}...)"
    )


def main() -> int:
    cleanup_leftovers()
    created_sids: list[str] = []
    try:
        print(f"Creating test repository {TEST_REPO} in live blood_foundry...")
        repo_res = rpc_call(
            FOUNDRY_SERVER_RPC,
            "server_create_repository",
            {"req": {"name": TEST_REPO, "description": "Step 2 Foundry HFlow E2E test"}},
        )
        assert repo_res["name"] == TEST_REPO, repo_res

        test_a_planner_foundry_roundtrip(created_sids)
        test_b_office_docx_png_foundry_bundle()
        print("ALL STEP 2 E2E TESTS PASSED")
        return 0
    finally:
        for sid in list(created_sids):
            try:
                rpc_call(PLANNER_PROJECT_RPC, "project_remove", {"project_sid": sid})
            except Exception:
                pass
        cleanup_leftovers()


if __name__ == "__main__":
    sys.exit(main())
