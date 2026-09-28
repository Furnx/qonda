# ADR-0002: Use C# and .NET for the backend

- **Status:** Accepted
- **Date:** 2026-09-28
- **Deciders:** the owner
- **Related:** "Decisions ahead" in [next-steps](../next-steps.md); the backend building blocks in [the architecture](../architecture.md)

## Context

The backend is the program behind the learner app. It covers the API, accounts, material intake, lessons and questions, the tutor, the answer checker, the progress tracker and the AI gateway. Its language was open. The browser app has to be TypeScript or JavaScript whatever the backend uses.

The owner wants to learn a stack that large South African employers use, such as banks and insurers. The owner looked closely at Java with Spring Boot and at C# with .NET.

Other forces:

- **Hardware.** The owner's laptop has 7.7 GB of RAM, so VS Code is comfortable but heavy editors are slow.
- **Hosting cost.** Hosting should cost close to nothing. The owner has an AWS account on the Free plan, and AWS Lambda runs .NET 10.
- **AI models.** During development the AI models are free-tier ones, such as Google's Gemini. Google publishes an official Gemini library for .NET.
- **Answer checking.** Checking numbers with units needs a units library. Python has the strongest libraries for checking algebra and processing documents, but the two MVP topics don't need algebra checking.

## Options considered

### Option 1: C# with .NET

- Pros:
  - Widely used by large companies.
  - Its minimal web style keeps the wiring visible in code.
  - A single C# file can run as a script, which helps quick experiments.
  - Official Gemini library, and a widely used units library (UnitsNet).
  - Runs on AWS Lambda.
- Cons:
  - Not installed yet.
  - Weaker than Python for algebra checking and document processing.
  - Slower start on Lambda after quiet periods.

### Option 2: Java with Spring Boot

- Pros:
  - Widely used by large companies.
  - Already installed, with Maven.
  - Official Gemini library.
  - Runs on AWS Lambda.
- Cons:
  - Spring Boot does a lot behind the scenes, which makes it harder to see why things happen.
  - The units library is less widely used.
  - Weaker than Python for algebra checking and document processing.
  - Slower start on Lambda after quiet periods.

### Option 3: Python

- Pros:
  - The strongest libraries for AI, documents and maths.
  - Easy to read.
- Cons:
  - Not the enterprise stack the owner wants to learn.
  - Types are optional, so some mistakes only show up when the code runs.

### Option 4: TypeScript

- Pros: the same language as the browser app.
- Cons: weaker document and maths libraries, and not the stack the owner wants to learn.

### Option 5: Go

- Pros: simple and fast.
- Cons: fewer libraries for this kind of work. Not installed.

## Decision

Option 1: C# on .NET, currently .NET 10, which is supported until November 2028. The main reason is the owner's goal of learning this stack; the options are otherwise close for this project.

Other languages may be mixed in where they are needed, for example a small Python service for something only Python does well. Each addition is decided on its own, with an ADR if it is significant.

Which .NET web framework and style to use is decided when the walking skeleton is built.

## Consequences

- The .NET SDK has to be installed on the owner's laptop.
- The system has at least two languages: C# for the backend and TypeScript or JavaScript for the browser app.
- If algebra checking or harder document processing is needed later, that part may become a separate Python service (option 3 in the architecture's first choice).
- On AWS Lambda, .NET responds more slowly to the first request after a quiet period. Fixes exist, such as compiling ahead of time, but they add setup.
- Changing the backend language later would mean rewriting the backend, so this is expensive to reverse once code exists.
