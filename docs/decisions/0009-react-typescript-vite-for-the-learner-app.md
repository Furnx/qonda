# ADR-0009: Build the learner app with React and TypeScript, using Vite

- **Status:** Superseded by [ADR-0011](0011-blazor-webassembly-for-the-learner-app.md)
- **Date:** 2026-09-28
- **Deciders:** the owner, with the assistant's recommendation on request
- **Related:** Q12; [ADR-0002](0002-use-csharp-and-dotnet-for-the-backend.md) (C# and .NET), [ADR-0008](0008-pwa-for-the-proof-of-concept.md) (PWA now, phone app later)

## Context

The learner app is a PWA ([ADR-0008](0008-pwa-for-the-proof-of-concept.md)). It covers:

- uploading material;
- lessons;
- questions and quizzes;
- a tutor chat whose replies appear as they are written;
- progress.

It talks to the C# backend.

Other forces:

- **What the owner knows.** The owner has written React and TypeScript before, and is learning C# and .NET on the backend.
- **Mobile data.** Mobile data is expensive for many South African learners (Q12).
- **A phone app later.** A phone app is planned for later.

## Options considered

### Option 1: React with TypeScript

- Pros:
  - Known to the owner.
  - A small first download.
  - Suits app-like screens such as a live chat.
  - Routes to a phone app: wrap it with Capacitor, or rebuild in React Native.
  - The most in-demand front-end skill, and common alongside .NET.
- Cons:
  - Two languages across the stack.
  - Node tooling can be slow inside a OneDrive folder.

### Option 2: Angular

- Pros: common in large companies, often with .NET.
- Cons: a big, opinionated framework that would be new on top of a new backend stack.

### Option 3: Vue or Svelte

- Pros: light and small downloads.
- Cons: new to the owner, with smaller ecosystems and fewer jobs.

### Option 4: Blazor WebAssembly

- Pros:
  - C# everywhere.
  - The front and back end can share C# types.
  - Route to a phone app through .NET MAUI.
- Cons:
  - A noticeably bigger first download.
  - A second new framework at the same time as the backend.
  - It adds little C# learning, because most of the C# is in the backend.

### Option 5: Server-rendered pages (Razor Pages)

- Pros: the smallest downloads, and all C#.
- Cons: feels less like an app. A live chat needs extra JavaScript, and wrapping it as a phone app is awkward.

## Decision

Option 1: React with TypeScript, built with Vite.

- **Why Vite.** It produces plain files that any static host can serve, and there is a plugin for the PWA's manifest and service worker.
- **Not Next.js.** It adds its own server, which isn't needed with a C# backend.
- **Blazor later, maybe.** The owner may learn Blazor another time.

## Consequences

- **Two languages.** The stack has two: C# for the backend and TypeScript for the learner app.
- **Keeping types in sync.** ASP.NET Core publishes an OpenAPI description of its API. TypeScript types are generated from that description, so the front end and back end can't silently drift apart.
- **The repository.** The learner app lives in its own folder in this repository ([ADR-0005](0005-keep-all-code-in-one-repository.md)). Its `node_modules` folder is ignored by git.
- **OneDrive.** Node's `node_modules` folder and .NET's build folders may slow OneDrive syncing. The owner will move the repository out of OneDrive if that becomes a problem.
- **Later route to a phone app.** Wrap the PWA with Capacitor, or rebuild the screens in React Native.
