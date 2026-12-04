# Security boundaries

- The project ships public templates and synthetic examples only. Never copy live profile files, secrets, personal data, runtime state, private skills or customer material into this repository.
- `workspace.py init` reads an explicit set of shipped files, refuses a preexisting destination and never opens runtime credentials or configuration. It does not install Hermes or grant project trust. Inspect any repository before running its code or trusting its skills.
- A project skill is instruction text, not an access-control policy. Use Hermes approvals and a separate restricted profile if you need to limit tools, network access, or what files an agent can read. The garden exercise asks for local-only work; this is not enforced isolation of the model or the agent.
- Ignore rules and secret scanners help catch accidents but don't cover everything. Review staged diffs and Git history before publishing. If a real credential was exposed, revoke or rotate it first, then assess history, forks and caches. Do not paste credentials into issues.

To report a potential leak, use [GitHub private vulnerability reporting](https://github.com/aievolutionpl/hermes-workspace-os/security/advisories/new) if available. Otherwise contact maintainers without including the value, affected personal data or an unredacted log in public.
