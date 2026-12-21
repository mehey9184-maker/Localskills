# Research sources and design provenance

This skill is an original LocalEats-specific synthesis. The sources below were studied for reusable workflow patterns; their text, code and proprietary implementation were not copied into this skill. The final instructions were grounded in LocalEats owner-approved repository documents and adapted to the specific project.

## Skill-authoring and evaluation methods

- [Agent Skills — Best practices for skill creators](https://agentskills.io/skill-creation/best-practices): ground skills in actual expertise and project artifacts; use progressive disclosure; calibrate instructions to task fragility; iterate on real execution evidence.
- [Agent Skills — Evaluating skill output quality](https://agentskills.io/skill-creation/evaluating-skills): create realistic test cases and assertions; compare with-skill and baseline runs in clean contexts; grade with observable evidence and record limitations.
- [Coveo UI Kit — Skill Authoring Best Practices](https://github.com/coveo/ui-kit/blob/0c07a29b6860a1e01fd65d9ec125f851789c5223/.agents/skills/creating-skills/references/best-practices.md): specific descriptions, one-level reference structure, concrete procedures and validation.

## Product marketing and customer research patterns

- [Corey Haines — Marketing Skills repository](https://github.com/coreyhaines31/marketingskills): shared product-marketing context that specialist marketing skills read; composable specialist workflows rather than one oversized marketing skill. The repository identifies itself as MIT-licensed.
- [Product Marketing Context skill](https://www.skills.sh/coreyhaines31/marketingskills/product-marketing-context): check existing context and change history first; avoid re-asking known questions.
- [Copywriting skill](https://www.skills.sh/coreyhaines31/marketingskills/copywriting): one audience/action, concrete benefits, customer language, truthful claims and voice consistency.
- [Customer Research skill](https://www.skills.sh/coreyhaines31/marketingskills/customer-research): analyse primary feedback, segment findings, preserve verbatim language responsibly, and label sample bias/confidence.

## Engineering workflow patterns

- [obra — Superpowers repository](https://github.com/obra/superpowers): problem framing before implementation, bounded plans, composable skills, YAGNI and test-driven development.
- [Systematic Debugging skill](https://www.skills.sh/obra/superpowers/systematic-debugging): root-cause evidence and hypothesis testing before patching.
- [Test-Driven Development skill](https://www.skills.sh/obra/superpowers/test-driven-development): demonstrate a regression test before implementing the smallest fix where practical.
- [Verification Before Completion skill](https://www.skills.sh/obra/superpowers/verification-before-completion): require fresh command output before claims of success.

## UX review patterns

- [UX Usability Review skill](https://www.skills.sh/ahmedhamadto/software-forge/ux-usability-review): evaluate task clarity, cognitive load, navigation, mobile usability and accessibility.
- [UI Polish Review skill](https://www.skills.sh/ahmedhamadto/software-forge/ui-polish-review): separately evaluate visual hierarchy, spacing, typography, surfaces and polish.

## LocalEats primary project evidence used in this draft

Repository content was inspected through the connected GitHub account during creation:

- [LocalEats Customer repository](https://github.com/mehey9184-maker/LocalEats-app), including `AGENTS.md`, `LocalEats_App_Functionality_Documentation.md`, `LOCAL_EATS_RELIABILITY_PLAN.txt`, `.agents/skills/localeats-pickup-launch/SKILL.md` and `docs/LOCALEATS_SCALABLE_IDEA_REGISTER.md`.
- [LocalEats Merchant Dashboard/API repository](https://github.com/mehey9184-maker/LocalEats-Dashboard.2), including `AGENTS.md`, `Vendor_LocalEats_App_Functionality_Documentation.md`, `.agents/product-marketing.md`, `.agents/skills/localeats-merchant-pickup/SKILL.md` and `docs/LOCALEATS_PRODUCTION_RELEASE_READINESS_2026-11-21.md`.

The repository facts reflect snapshots inspected for this skill design, not guaranteed current live state. The skill explicitly requires agents to re-read current docs, code, branches, flags and releases at invocation time.

## User research method, consent and privacy references

The Customer Research v0.2.0 review added the following public method references (accessed 2026-12-22). They inform research-process design; they are not legal advice for LocalEats:

- [GOV.UK Service Manual — Plan a round of user research](https://www.gov.uk/service-manual/user-research/plan-round-of-user-research): start from the decision and research objectives, recruit relevant participants and plan consent and session logistics.
- [GOV.UK Service Manual — Finding user research participants](https://www.gov.uk/service-manual/user-research/find-user-research-participants): recruitment channels and contexts create selection bias; use varied approaches and include people with different access needs.
- [GOV.UK Service Manual — Getting informed consent for user research](https://www.gov.uk/service-manual/user-research/getting-users-consent-for-research): explain purpose, data collection, use/sharing, voluntary participation, withdrawal, retention, observation and recording.
- [GOV.UK Service Manual — Taking notes and recording research sessions](https://www.gov.uk/service-manual/user-research/taking-notes-and-recording-user-research-sessions): obtain consent before notes/recording, keep observations distinct from interpretation, and secure/delete research material appropriately.
- [GOV.UK Service Manual — Managing user research data and participant privacy](https://www.gov.uk/service-manual/user-research/managing-user-research-data-participant-privacy): collect only needed data, define retention and manage participant information securely.
- [Nielsen Norman Group — User Interviews 101](https://www.nngroup.com/articles/user-interviews/): interviews capture reported behaviour and can be affected by recall, social-desirability and leading-question bias; complement with observation or behavioural data where relevant.
- [Nielsen Norman Group — Qualitative User-Research Methods: An Overview](https://www.nngroup.com/articles/qual-research-methods/): choose methods by research objective, account for variation between user groups and analyse as research proceeds.
