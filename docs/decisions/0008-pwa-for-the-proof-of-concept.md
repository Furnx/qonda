# ADR-0008: Build the learner app as a web app (PWA) for the proof of concept, with a phone app later

- **Status:** Accepted
- **Date:** 2026-09-28
- **Deciders:** the owner
- **Related:** Q12; brief sections 11 and 18 (mobile-first, proof of concept first); [ADR-0002](0002-use-csharp-and-dotnet-for-the-backend.md) (C# and .NET), [ADR-0007](0007-use-aspnet-core-identity.md) (sign-in)

## Context

Qonda is mobile-first (brief section 18). The first deployable version is a proof of concept without real learners, built by one person, and costs should stay at zero. The owner intends to turn Qonda into a phone app later.

The owner knows React and TypeScript. The architecture keeps all teaching logic in the backend, so the learner app only shows screens and sends the learner's actions to the backend.

## Options considered

### Option 1: Web app, installable (a PWA)

A website that works well on phones. Learners can use it in the browser, or add it to their home screen like an app.

- Pros:
  - Reaches every phone through a link, with no app store and no store fees.
  - Free static hosting exists.
  - Upload and the camera work.
  - One codebase.
- Cons:
  - Some phone features are limited, especially on iPhones.
  - Offline support is weaker than in a phone app.

### Option 2: Cross-platform phone app (React Native, Flutter or .NET MAUI)

- Pros: real Android and iOS apps, full phone features, and the strongest offline support.
- Cons:
  - Store registration fees and review processes.
  - More to set up and distribute for a proof of concept.

### Option 3: Separate native apps (Kotlin and Swift)

- Pros: the best result on each platform.
- Cons: two new languages and two apps for one developer.

## Decision

Option 1, a PWA, for the proof of concept. A phone app is planned later. The framework is a separate decision.

## Consequences

- The PWA talks to the C# backend over HTTPS. The backend doesn't care what kind of app is calling it, so a later phone app reuses the whole backend.
- Sign-in has to serve both. .NET's sign-in can use cookies for the browser and tokens for a future phone app, from the same accounts.
- If the PWA and the backend are on different web addresses, the backend must allow the PWA's address (CORS).
- The PWA works as an ordinary website first. The installable parts are:
  - a manifest, which describes the app's name and icon;
  - a service worker, a script that can cache files for faster and offline use.

  These can be added at any point. When they are, updates must replace the cached files so learners don't keep an old version.
- Routes to a phone app later:
  - wrap the PWA, for example with Capacitor, or PWABuilder for Google Play;
  - rebuild the screens in React Native;
  - rebuild them in .NET MAUI, which can reuse Blazor screens.

  Which route fits best depends partly on the framework chosen next.
- Revisit this if the proof of concept needs phone features that the browser can't provide.
