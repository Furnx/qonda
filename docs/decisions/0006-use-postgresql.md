# ADR-0006: Use PostgreSQL as the database

- **Status:** Accepted
- **Date:** 2026-09-28
- **Deciders:** the owner
- **Related:** Q2; [ADR-0002](0002-use-csharp-and-dotnet-for-the-backend.md) (C# and .NET), [ADR-0004](0004-one-modular-backend-split-only-when-needed.md) (one modular backend), the main records in [the architecture](../architecture.md)

## Context

Qonda's data is strongly relational. Learners, curriculum items, materials, sections, lessons, questions, attempts and progress all point at one another.

The first deployable version is a proof of concept without real learners (brief section 18). It should be built properly, and it has to be deployable. Costs should stay at zero. The owner has AWS credits and is considering AWS Lambda for hosting, which keeps no files between runs.

The free-tier facts below were checked on 2026-09-28.

## Options considered

### Option 1: PostgreSQL

Open source, and free for any use.

- Pros:
  - Offered by every major cloud and by specialist hosts. Neon's free tier (0.5 GB) is permanent, needs no card, and wakes from sleep in a few hundred milliseconds.
  - Hosts can run on AWS, near Lambda.
  - Mature support in .NET (Entity Framework Core).
  - Very widely used.
  - Never a licence to pay.
- Cons:
  - The free tiers are small.
  - It is less common than SQL Server in .NET companies.

### Option 2: SQL Server

Microsoft's database, with free Express and Developer editions. Azure SQL is the cloud version.

- Pros:
  - The most generous free tier: 32 GB, with 7-day point-in-time restore.
  - The classic partner for .NET, and a staple of large South African employers.
- Cons:
  - Cheapest only on Azure, which would add a second cloud to the AWS plan.
  - The first connection after a pause can fail while the database resumes.
  - Licence costs beyond the free editions.
  - Heavier to run locally.

### Option 3: MySQL

Open source.

- Pros: widely used for websites.
- Cons: no advantage for this project, and no host found where it stays free.

### Option 4: SQLite

A database held in a single file.

- Pros: no setup at all.
- Cons: it doesn't suit Lambda, which keeps no files between runs. It would have to be replaced before deploying.

## Decision

Option 1, PostgreSQL. It works at every stage without a switch: on the laptop, on a free host for the proof of concept, and as a paid managed database later. It fits the AWS hosting plan.

The host is decided when the proof of concept is deployed. The owner does not plan to use Supabase.

## Consequences

- The backend talks to the database through Entity Framework Core, using the Npgsql provider.
- For development, the owner can use a free hosted database directly or install PostgreSQL locally. Neither needs much from the laptop.
- If the app runs on Lambda, many copies can each open a connection, so the host's connection pooler should be used.
- Before real learners arrive, check where the chosen host keeps its data (Q2).
- Supabase's ready-made sign-in is off the table, so sign-in is a separate decision.
