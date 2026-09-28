# ADR-0011: Build the learner app with Blazor WebAssembly

- **Status:** Accepted
- **Date:** 2026-09-28
- **Deciders:** the owner
- **Related:** supersedes [ADR-0009](0009-react-typescript-vite-for-the-learner-app.md); Q12; [ADR-0002](0002-use-csharp-and-dotnet-for-the-backend.md) (C# and .NET), [ADR-0008](0008-pwa-for-the-proof-of-concept.md) (PWA now, phone app later), [ADR-0010](0010-ai-gateway-on-microsoft-extensions-ai.md) (AI gateway)

## Context

[ADR-0009](0009-react-typescript-vite-for-the-learner-app.md) chose React with TypeScript for the learner app. The assistant had recommended React, with Blazor second. The same day, the owner looked more closely at Blazor, having seen experienced developers use it and senior roles advertised for it.

The main arguments against Blazor were its bigger first download (Q12) and its start-up time on cheap phones. Two new facts changed their weight:

- **Download size.** Blazor WebAssembly's first download is roughly 1–3 MB, compressed. The owner judges that negligible for South African high-school learners. It is cached after the first visit, and later updates download only the files that changed.
- **Start-up time.** The browser has to start the .NET runtime on every cold start, not only the first. On budget phones that can take a few seconds. The owner judges this acceptable, because most learners will be fine and skeleton loaders will soften the wait. The owner chose not to run the proposed comparison experiment.

## Options considered

### Option 1: React with TypeScript (ADR-0009)

- Pros:
  - Known to the owner.
  - The smallest first download and the quickest start-up.
  - The largest ecosystem.
  - Routes to a phone app: wrap it with Capacitor, or rebuild in React Native.
- Cons:
  - Two languages across the stack.
  - Front-end and backend types need generating to stay in sync.

### Option 2: Blazor WebAssembly

- Pros:
  - C# everywhere, with code shared between the backend and the learner app, such as types and validation rules.
  - It shares a lot with ASP.NET Core: C#, Razor, dependency injection and tooling.
  - A coherent skill set for .NET employers.
  - A route to a phone app through .NET MAUI, which can reuse the same components.
- Cons:
  - A bigger first download.
  - Start-up takes a few seconds on budget phones, on every cold start.
  - A smaller ecosystem than React's.

## Decision

Option 2: Blazor WebAssembly, running in the browser, built as a PWA. It supersedes ADR-0009.

The owner values C# across the whole stack, shared code, and the .NET skill set more than the start-up cost, which they judge acceptable for learners.

## Consequences

- **Rendering.** Blazor's live-server mode is not used. It needs a long-lived connection, which serverless hosting such as Lambda and unreliable mobile connections don't suit. Server prerendering, which sends the first screen as plain HTML, uses ordinary web requests and remains an option. It is decided when the learner app is built.
- **Loading screens.**
  - Components can't render until .NET has started, so the start-up loading screen, a "skeleton", must be plain HTML and CSS in the page itself.
  - Skeleton loaders inside the app then cover waits for data, such as lessons and tutor replies.
- **Shared code.** Types shared by the backend and the learner app live in a shared C# project. The OpenAPI description of the API is still useful for any non-.NET client in future.
- **Languages.** [ADR-0002](0002-use-csharp-and-dotnet-for-the-backend.md)'s note that the system would have at least two languages no longer holds. Small amounts of JavaScript may still be needed for browser features that Blazor doesn't cover, called through Blazor's JavaScript interop.
- **Keeping it light.** Start-up time is kept down with trimming, loading parts of the app only when needed, and keeping the app lean. Ahead-of-time compilation is a trade-off, not a default, because it makes the download bigger.
- **The phone app later.** The route is .NET MAUI reusing the Blazor components, or wrapping the PWA.
- **Measuring it.** Start-up time is worth measuring on a budget phone once the app exists, and a performance target belongs with Q12.
- **Revisit this** if start-up times on learners' phones turn out to be worse than expected.
