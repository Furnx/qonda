# ADR-0007: Use .NET's own sign-in (ASP.NET Core Identity)

- **Status:** Accepted
- **Date:** 2026-09-28
- **Deciders:** the owner
- **Related:** Q2; brief section 12 (roles later); [ADR-0002](0002-use-csharp-and-dotnet-for-the-backend.md) (C# and .NET), [ADR-0006](0006-use-postgresql.md) (PostgreSQL)

## Context

Once the proof of concept is deployed, it needs sign-in. Otherwise anyone who finds its web address can use up the free AI allowance and fill the database. On the laptop, the walking skeleton can use a fixed test learner.

Costs should stay at zero, and hosting is still undecided. Supabase, and therefore its sign-in, is ruled out (ADR-0006). Later, most real learners will be under 18, so parental consent (Q2) will apply whoever handles sign-in. Teachers and schools will later need roles (brief section 12).

The free-tier facts below were checked on 2026-09-28.

## Options considered

### Option 1: ASP.NET Core Identity

.NET's built-in sign-in. Users and hashed passwords live in Qonda's PostgreSQL database.

- Pros:
  - Free, always, and works on any host.
  - All C#, and part of the stack the owner wants to learn.
  - Learners' accounts sit with their attempts and progress.
  - Supports roles.
  - No users to migrate if anything else changes.
- Cons:
  - The owner is responsible for applying updates and configuring it properly.
  - Confirmation and password-reset emails need an email service.

### Option 2: Amazon Cognito

AWS's sign-in service. The backend checks the tokens it issues.

- Pros:
  - Free for 10,000 users a month, and the free tier doesn't expire.
  - AWS handles passwords, email checks, password resets and brute-force protection.
  - Sign-in with Google is built in.
- Cons:
  - Known for fiddly configuration.
  - Users live outside Qonda's database and would need migrating to move away.
  - The owner learns AWS's settings rather than how sign-in works.

### Option 3: Sign in with Google only

- Pros: Qonda never stores a password.
- Cons: many learners under 18 won't have, or be allowed, a Google account. It also ties sign-in to Google.

Other ready-made services, such as Auth0, Microsoft Entra External ID and Firebase Authentication, work like Option 2.

## Decision

Option 1, ASP.NET Core Identity. The owner had it in mind independently, and it was also the assistant's recommendation when the owner asked for one.

## Consequences

- **Accounts live in Qonda's database.** Learner accounts are stored in PostgreSQL, next to the rest of Qonda's data.
- **The owner owns the security settings.** That means applying .NET security updates and knowing the settings, such as locking an account after repeated wrong passwords.
- **Email waits.** Identity creates confirmation and password-reset links but doesn't send them. An "email sender" in Qonda's code hands them to an email service. Until one is chosen:
  - in development, the links are written to the app's log;
  - for the proof of concept, accounts are created directly, and forgotten passwords are reset by the owner.
- **An email service will be needed** before learners reset their own passwords, and probably for parental consent (Q2). It will also need a domain name set up so the emails don't land in spam.
- **Revisit this** if looking after sign-in security becomes more than the owner wants to carry.
