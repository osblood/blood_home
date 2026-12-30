# What We Learned

**Things we would have liked to know on day one.** They are from our own work in the last days of 2026, with Blood 0.0.26 and 0.0.28.

## About Blood

- **Name the version, and move on purpose.** From 0.0.26 to 0.0.28 some of our code was refused, for good reasons. `workspace.blood` names the version for each repo, so they can move one by one.
- **Write what a function needs at the edge.** Layers such as a database are given at `main`, or at the start of a test. Below that, functions only say `needs`.
- **A library that asks for a new right breaks the build.** That is annoying once, and then you see why: you find out before it runs.
- **Memory grows with threads.** Each worker keeps what it used once. Our proxy has 128 of them, and it shows in the numbers.

## About porting

- **Keep the contract, and the port can be tested.** We send the same calls to both programs and compare the answers. The proxy gets the same 306 requests as the one in Rust.
- **Compare stored files too.** Let each program open the file of the other.
- **Do not copy the old bugs, but write down where you differ.** Each port has a list of that.
- **A different design is sometimes better than a port.** The whiteboard and the communicator got a new, shorter contract.

## About measuring

- **Look at processor time.** On a busy machine, requests per second swing wildly.
- **Read every answer.** A server that answers fast and wrong wins every simple test.
- **Write down what is worse.** It is the first thing that somebody else will find.
