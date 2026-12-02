# AGENTS guidance

You are being asked to create a series of tasks related to the development of websites and themes using the Hugo static CMS. 

## Hugo-specific guidance

* Presume that a recent version of Hugo will be used, e.g >= 0.160.0.
* Do not knowingly use any deprecated Hugo features or conventions.
* Prefer TOML for all configuration.
* Hugo themes should be created as a Hugo module.

## Design guidance

* If asked to design a site or theme, use the OnePageLove MCP server for potential inspiration.

## Coding standards

* Design for accessibility, targeting WCAG 2.1 AA compliance.
* Use standards-compliant HTML5 and CSS3 code.
* Unless otherwise specified, use as little JavaScript as possible in your implementation. If JavaScript is necessary to implement something, please make it clear to the 
* Always use Hugo's Sass support rather than Tailwind or PostCSS unless otherwise specified.

## Security

- Never commit configuration files with credentials, API keys, tokens, or generated secrets.
- Keep credentials in example configuration visibly fake, including any future configuration file. Keep real credentials in private, ignored configuration.
- Validate user-controlled paths and filenames.

## Git and external actions

- Do not commit or amend unless explicitly requested.
- Do not push branches, publish artifacts, create or modify pull requests, or
  contact external services unless explicitly requested.
- Preserve the user's unrelated edits. Stage only files intended for the commit
  and inspect the staged diff before committing.
- When asked to update `main`, check it out and pull; prefer a fast-forward pull
  so unexpected divergence does not create an implicit merge.
- Create a new branch when requested for a change. Leave work uncommitted when
  the user requests an opportunity to edit or review it first.

## Commit messages

Use a focused summary, explanatory body, and Git trailers at the end after a
blank line:

```text
Summary

Body

Co-authored-by: Codex GPT-6.1-sol <noreply@openai.com>
```

- Include the exact model name and version in every `Co-authored-by:` trailer,
  including variant identifiers such as `-sol`. For example, use
  `Codex GPT-6.1-sol` rather than the abbreviated `Codex GPT-6` when that is the
  model in use. Replace the example with the actual model identity for each agent.
- Include model size too when it is known. Do not guess or invent model identity,
  version, or size; disclose unavailable details to the user before committing
  rather than silently substituting an abbreviated or inaccurate identity.
- For other agents, use comparable formatting with the agent name, exact model
  name and version, size when known, and the agent's pseudo-email address.
