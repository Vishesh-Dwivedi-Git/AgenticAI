# AI Debugging Assistant for Embedded Boards

**Owner:** [Your name]  |  **Status:** Proposal  |  **Pilot length:** [4 weeks, adjust]

---

## 1. Problem

Our engineers debug embedded boards remotely. For each issue they typically:

- read boot, serial, and kernel logs
- search datasheets and register maps
- trace the relevant firmware code
- write up what happened

This work is manual and repetitive, and it depends on who knows the board best.

**Example from our team:** [one real debugging task, and roughly how long it takes]

## 2. Proposal

Build an AI assistant that helps an engineer investigate a board issue. The engineer describes the problem, and the assistant:

1. searches the logs and reads the relevant parts
2. looks up the answer in the board's docs
3. points to the related firmware code
4. returns a short report: likely cause, evidence (line numbers, page citations), confidence, and suggested next steps

The assistant uses tools to read logs, docs, and code. It does not paste whole files into a prompt, so it can handle large inputs.

## 3. Scope of the pilot (read-only)

**Included**

- Log analysis: find errors, show context, and identify the earliest failure
- Docs Q&A: answers from board datasheets and notes, with citations
- Code lookup: search and read firmware source
- Structured report for every investigation

**Not included in the pilot**

- No access to live boards
- No changes to code, files, or devices
- No flashing, rebooting, or builds

## 4. How it works

| Step | What happens |
|---|---|
| Onboard a board | Add its docs and code. The assistant indexes them and keeps a short board profile. |
| Ask a question | The engineer describes the issue in plain language. |
| Investigate | The assistant calls log, docs, and code tools, several in parallel. |
| Report | It returns a structured finding with evidence, and the engineer decides what to do. |

## 5. Success measures

We will measure these on a test set of [N] past issues with known causes:

- **Accuracy:** how often the assistant finds the correct cause
- **Evidence quality:** whether the cited lines and pages actually support the claim
- **Time:** minutes per investigation, compared with the manual process
- **Cost:** model cost per investigation

Target for the pilot: [set together after a first test run]

## 6. Risks and how we handle them

| Risk | Mitigation |
|---|---|
| Sensitive data sent to a model | Use only the company-approved model and proxy. [Confirm what data is allowed.] Practice with public or sanitized material until confirmed. |
| Wrong or invented answers | Every claim must cite a log line or document page. Answers are checked against the evidence. The engineer makes the final decision. |
| Safety of real boards | The pilot is read-only. Any later board access uses an allowlist of commands and human approval for any change. |
| Runaway cost or loops | Limits on model calls and tool calls per investigation. |

## 7. Plan

| Phase | Work | Result |
|---|---|---|
| 1. Log and code analyst | Tools for logs and firmware, structured report, test set | Demo on [N] real or sanitized issues |
| 2. Docs Q&A | Index board docs, answers with citations | Measured retrieval quality |
| 3. Evaluation | Run the test set, record accuracy, time, and cost | Pilot report |
| Decision | Continue, adjust, or stop | Go or no-go for the next stage |

## 8. Possible next stages (only after the pilot)

1. Read-only commands on test boards over SSH or serial, using an allowlist
2. Proposed patches as diffs for a person to review
3. Build and test runs in a controlled environment
4. Write actions such as flashing, with human approval for each step

## 9. Resources needed

- Access to an approved model endpoint (existing proxy: [confirm])
- A set of past issues with known causes, and board docs [owner and access]
- About [X] hours per week from an engineer for review and feedback

## 10. Open questions

- [ ] Which firmware and log data is allowed to go through the approved model?
- [ ] Which board or product is the best first candidate?
- [ ] How do engineers connect today (SSH, serial, JTAG, vendor tools)?
- [ ] Who will review the pilot results?

## 11. The ask

Approval to run a [4]-week read-only pilot on [board or team], with a go or no-go review at the end.
