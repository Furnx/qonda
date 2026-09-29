# ADR-0014: Serve the learner app from the backend, as a Blazor Web App

- **Status:** Accepted
- **Date:** 2026-09-29
- **Deciders:** the owner, following the assistant's recommendation
- **Related:** Q12; [ADR-0004](0004-one-modular-backend-split-only-when-needed.md) (one modular backend), [ADR-0007](0007-use-aspnet-core-identity.md) (sign-in), [ADR-0008](0008-pwa-for-the-proof-of-concept.md) (PWA), [ADR-0011](0011-blazor-webassembly-for-the-learner-app.md) (Blazor WebAssembly)

## Context

[ADR-0011](0011-blazor-webassembly-for-the-learner-app.md) chose Blazor WebAssembly, running in the browser, and left server prerendering to be decided when the learner app is built. That is now, at the start of the walking skeleton.

Two jobs need doing: handing the learner app's files to the browser, and answering the app's requests (the API). The question is whether one program does both.

Checked in Microsoft's documentation on 2026-09-29:

- For .NET 8 and later, a Blazor WebAssembly app is either part of a **Blazor Web App**, served by ASP.NET Core, or a **standalone** app, served as static files by a web server such as Nginx. The older "ASP.NET Core hosted" template only exists up to .NET 7.
- The PWA template (`dotnet new blazorwasm --pwa`) is for standalone apps only, and Microsoft's PWA guidance, including offline caching, covers only them.

## Options considered

### Option 1: A Blazor Web App

One ASP.NET Core app serves the learner app and hosts the API. It works like Next.js.

- Pros:
  - One app at one address, on the laptop and on the server. Sign-in cookies work without cross-origin setup (CORS).
  - Microsoft's default model since .NET 8, with an official sign-in template.
  - Server prerendering is available, which sends the first screen as HTML. That helps start-up on budget phones (Q12).
  - One thing to run and deploy.
- Cons:
  - No PWA template. Making the app installable means adding a manifest and a service worker by hand.
  - The learner app is tied to its host.

### Option 2: A standalone Blazor WebAssembly app and a separate API

Two programs, joined under one address by a web server such as Caddy. It works like a React app built with Vite, next to an Express API.

- Pros:
  - The official PWA template and guidance, including offline caching.
  - The app's files can be served from a CDN, close to users, and still load when the backend is down.
  - The frontend and backend can be deployed, scaled or replaced separately.
- Cons:
  - Two programs to run on the laptop, with CORS in development.
  - Cookie sign-in needs custom code.
  - No prerendering without restructuring.

## Decision

Option 1: a Blazor Web App. The whole learner app uses the WebAssembly render mode, so it runs in the browser, as ADR-0011 requires. Blazor's live-server mode is not used. Prerendering is off to start with.

Option 2's strengths matter most with teams, scale, or an offline-first app. For one developer, on one server, with cookie sign-in and slow phones to think about, option 1 is simpler.

## Consequences

- **One host.** The server project is the "backend API and accounts" building block. It serves the learner app, hosts the API and wires up the modules (ADR-0004). The learner app is a separate project that runs in the browser, and shared types live in a third.
- **Start-up screen.** With prerendering off, the page shell shows a plain HTML and CSS loading placeholder until .NET has started in the browser (ADR-0011).
- **Prerendering later.** It can be turned on for the whole app or for single pages, if measurements on a budget phone call for it (Q12). Components then render twice, once on the server and once in the browser, so loading data has to allow for that.
- **Installing.** The manifest and service worker are added by hand when installability is wanted (ADR-0008). Offline caching would need its own design, because Microsoft's guidance doesn't cover this model.
- **A phone app later** calls the same API, signing in with tokens rather than cookies (ADR-0008).
- **Revisit this** if the frontend needs to be served from a CDN, offline use becomes a priority, or separate teams need to ship the frontend and backend on their own schedules. Moving to option 2 means moving the learner app into a standalone project, and gets a new ADR.
