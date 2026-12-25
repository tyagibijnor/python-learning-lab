
# ChatApp – Learning Log

**Author:** Navneet Tyagi

## Project Objective

Build a Python TCP client-server chat application while learning socket programming, networking, communication protocols, testing and Git practices.

## Milestone 1 – Client to Server Communication

**Status:** Completed

### Concepts learned

- Creating TCP sockets
- Binding server address
- Listening for connections
- Accepting client connections
- Connecting a client
- Sending and receiving bytes
- Encoding and decoding messages

### Implementation

Client sends:

`Hello Server, I am Client!`

Server receives and displays the message.

## Milestone 2 – Bidirectional Communication

**Status:** Completed

### Concepts learned

- Client-to-server communication
- Server-to-client communication
- `sendall()`
- `recv()`
- `encode()`
- `decode()`

### Implementation

Client sends:

`Hello Server, I am Client!`

Server responds:

`Hello Client, message received!`

Client successfully receives and displays the response.

### Execution verification

Server output confirmed successful receipt and response transmission.

Client output confirmed successful response reception.

### Git commit

Commit: `fb4feee`

Message:

`feat: implement bidirectional client-server communication`

## Milestone 3 – Continuous Messaging

**Status:** Planned

### Topics

- While loops
- Multiple messages over one connection
- Graceful connection termination
- Client-server communication lifecycle

## Learning Rules

1. Understand each concept before implementation.
2. Record exact code before and after changes.
3. Explain important lines.
4. Record execution commands and expected outputs.
5. Verify actual outputs.
6. Run appropriate tests.
7. Review code before committing.
8. Maintain meaningful Git commits.
