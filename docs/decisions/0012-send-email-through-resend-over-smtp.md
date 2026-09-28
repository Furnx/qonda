# ADR-0012: Send email through Resend over SMTP, from Qonda's own domain

- **Status:** Accepted
- **Date:** 2026-09-28
- **Deciders:** the owner, following the assistant's recommendation
- **Related:** Q2; [ADR-0007](0007-use-aspnet-core-identity.md) (sign-in and the email sender)

## Context

.NET's sign-in creates confirmation and password-reset links but doesn't send them ([ADR-0007](0007-use-aspnet-core-identity.md)). Parental consent (Q2) will probably need email too.

Other forces:

- **Cost.** Costs should stay at zero, except that the owner accepts buying a domain. Emails need a domain the owner controls, set up with SPF, DKIM and DMARC records, so that they don't land in spam.
- **Hosting.** Hosting is still undecided, including whether to stay on AWS. It is decided before step 4.

The facts below were checked on 2026-09-28.

## Options considered

### Option 1: Amazon SES

- Pros:
  - Among the most widely used services.
  - $0.10 per 1,000 emails after the AWS credits.
  - Sits in the same account as possible AWS hosting.
- Cons:
  - No free tier of its own after the credits.
  - Keeping it past the AWS Free plan's 6 months needs a paid plan.
  - New accounts start in a sandbox that sends only to verified addresses, at most 200 a day, until production access is granted.

### Option 2: Resend

- Pros:
  - Free for 3,000 emails a month (at most 100 a day) and 3 domains, with no card needed.
  - Works whatever the host is.
  - Quick setup.
  - Offers both SMTP and an API.
- Cons:
  - Newer, with a shorter track record.
  - The daily cap.
  - Another company handles learners' email addresses.

### Other options

Established services such as Twilio SendGrid, Mailgun and Postmark were named, but their free plans were not checked. Running a mail server was ruled out, because a new server's emails rarely reach inboxes.

## Decision

Resend. Qonda sends through SMTP, using MailKit, .NET's standard email library, rather than Resend's API. Emails come from a domain the owner buys.

## Consequences

- **Swapping providers.** The email sender from ADR-0007 is the only code involved. Because it speaks SMTP, which almost every provider supports, moving to SES or another provider is a settings change, not a code change.
- **The domain.** Buy it from a registrar that includes free DNS, and add the SPF, DKIM and DMARC records Resend provides. Don't use AWS's DNS service for it, because that charges monthly.
- **Delivery reports come later.** They tell Qonda when an email bounces or is marked as spam. They need three things:
  - a webhook endpoint in the backend, reachable over HTTPS;
  - a signature check on each request;
  - a status on the learner's account, with rules: stop sending to addresses that bounce, and never email addresses that complained.

  Whether Resend's webhooks fire for emails sent through SMTP is **unverified**. It can be tested with Resend's test addresses. If they don't fire, the email sender switches to Resend's API.
- **The daily cap.** Resend's free plan allows at most 100 emails a day, which is enough for the proof of concept and early learners. Growth would mean a paid plan or a switch through SMTP.
- **Learners' data.** Before real learners arrive, check where Resend stores data and what its terms say (Q2).
