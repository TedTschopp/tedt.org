---
layout: post
title: "Harness, Loop and Graph: The Three Layers Every AI Agent Runs On"
subtitle: "The test passed. Where’s the file?"
permalink: /Harness-Loop-and-Graph/
date: 2026-12-31 22:22:34 -0800
author:
  name: Ted Tschopp
  url: https://tedt.org/
  avatar: https://secure.gravatar.com/avatar/a76b4d6291cecb3a738896a971bfb903?s=512&d=mp&r=g
source: "Original Content"
excerpt: "A missing report and a $31.50 discrepancy in an invoice show how to tell which part of an AI agent needs fixing."
description: "Follow two Safari export tickets from the first click through testing, review and release. See how a harness, loops and a graph work together in an AI agent."
seo-title: "AI Agents Explained With a Harness, Loops and a Graph"
seo-description: "Use two Safari export bugs to learn how to design and evaluate AI agents. Includes 12 diagrams, 16 common failures and a 22-point checklist."
categories:
  - AI
  - Computers
tags:
  - AI agents
  - software engineering
  - agent evaluation
  - Codex
  - GitHub Copilot
  - Visual Studio Code
keywords:
  - agent harness
  - verification loops
  - workflow graphs
  - AI agent evals
image: "/img/2026-12/harness-loop-and-graph/Harness-Loop-and-Graph-Hero.webp"
image-alt: "Black brackets hold a red loop around a compass needle. A path from its center branches, with one route ending in a download tray."
image-title: "Harness, Loop and Graph"
image-credits-title: "Harness, Loop and Graph"
image-credits-URL: "https://tedt.org/img/2026-12/harness-loop-and-graph/Harness-Loop-and-Graph-Hero.webp"
image-artist: "Ted Tschopp using ChatGPT"
image-artist-URL: "https://tedt.org/"
image-description: "The brackets mark the limits of the harness. The red arrow shows the loop. One path through the graph delivers the file the customer expected from Safari."
image_width: 1672
image_height: 941
mastodon-skip: true
---

*December 2026 · The product examples reflect the documentation and release notes available at the end of the month. The tickets, test accounts and costs are examples.*

## 1. What Did the Agent Actually Fix?

Suppose you work in Accounts Payable. You have a report open in Safari on your Mac. You click **Export**. Nothing happens.

You click it again.

Before you write to the help desk, you open the Downloads folder. If there are two copies of the report in there, you can delete one and get on with your work.

There aren’t any.

How much of that little exercise made it into the email?

> The Export button on the Reports page does nothing in Safari.

An hour later a developer can show you a passing test. The test opens the Reports page, finds the **Export** button and clicks it.

You ran that test twice before you sent the email.

**Where’s the file?**

A good many agent failures get fixed at the wrong layer. Somebody rewrites the prompt, adds a few pages of instructions or tries a more capable model. What would any of those changes accomplish if the only test the agent could run stopped at the click?

<a id="figure-01-field-guide"></a>

[![The harness surrounds the graph. The repair loop is on attempt three of five before review and human approval.](/img/2026-12/harness-loop-and-graph/Figure-01.svg){: .img-fluid .w-100 }](/img/2026-12/harness-loop-and-graph/Figure-01.svg)

*Figure 1. Follow the report ticket from the customer’s email to a change a person can approve. Each diagram opens at full size.*

### How a Model Call Became a Program

In [April 2023](https://x.com/karpathy/status/1642598890573819905), Andrej Karpathy compared a single call to a language model to a single instruction on a computer. What could you do if you put a number of those calls together, gave the program some tools and fed the results back into it?

By [June 2025](https://x.com/karpathy/status/1937902205765607626), Karpathy was making a case for the term *context engineering*. The question had grown from how to word a request to what information ought to be in front of the model when it makes a decision.

Take a look at [Matt Pocock’s account of the year that began in November 2025](https://x.com/mattpocockuk/status/2122287575557706226). His November 2026 chronology takes a rather entertaining trip through loops, reusable skills, software factories and the rediscovery of the value of reading the code.

Ask a computer to write a program for you and you have a rather interesting problem. How much of another program do you have to write to find out what the first one did?

[OpenAI’s description of the Codex harness](https://openai.com/index/unlocking-the-codex-harness/) gives you an idea of how that work gets divided up. Several applications use the same machinery to call the model, run tools and return the results. The application you’re using determines how you see the work and where you get a chance to intervene.

### Space, Time and Structure

A language model can suggest looking in the Downloads folder. An agent can ask a tool to open the folder, read the result and decide what to do next.

What else would it take to put that support ticket in the hands of an agent?

<div class="table-responsive" markdown="1">

| Layer | Question | On the Reports page |
| :--- | :--- | :--- |
| **Harness** · space | What can the agent see, change, remember and check? | Can it open Safari on a Mac and look in the Downloads folder? |
| **Loop** · time | What does it try again? What tells it to stop? | When the file fails to appear, does the agent get the error and another chance to fix it? |
| **Graph** · structure | Which paths can the work take? Who decides what happens next? | Who can approve the change? When can the customer be told to try again? |
{: .table .table-striped .align-middle }

</div>

<a id="figure-02-three-layers-nested"></a>

[![Triage, reproduction, the repair loop, review and release run inside a harness with tools, permissions, context, state, sensors, traces and a sandbox.](/img/2026-12/harness-loop-and-graph/Figure-02.svg){: .img-fluid .w-100 }](/img/2026-12/harness-loop-and-graph/Figure-02.svg)

*Figure 2. The three layers, nested. The repair loop runs inside one step of the graph. The harness supplies the working environment.*

In this example, the harness supplies the working environment. The graph lays out the steps from the email to the reply. One of those steps may take several trips through a loop. On each trip the model gets to make a decision.

It’s quite possible to buy all three in the same product. It helps to be able to take them apart when something goes wrong.

### What Would Close the Ticket?

Give the report its own ticket, `EXP-41`. Start with the application the customer was using. Sign in with a test account, open the Reports page in Safari, click **Export** and watch the download fail. Save that test.

A proposed fix has to pass the very test that failed, along with the other checks on the project. A person reviews the change and decides whether to merge it. When the release goes out, somebody still has to establish that the version serving the customer includes the change and that Safari downloads the right report.

Then the customer gets one reply.

Notice how many perfectly reasonable answers there are to the question, “Is it fixed?” The programmer can give you one when the test passes. The person responsible for the release can give you another when the new version goes into production.

The person in Accounts Payable is going to look in the Downloads folder.

## 2. The Harness Gives the Agent a Place to Work

How long does it take a new employee to get a laptop, access to the source code, a test account and somebody to explain how to start the application?

Now suppose the employee is an agent and tomorrow morning you’re going to hire it all over again.

The **harness** gives the agent a working environment and a way to use it. It also limits what the agent can do, keeps track of what happened and gives somebody else a way to check the work.

### Brain, Hands and Session

<div class="table-responsive" markdown="1">

| Part | What it does | What happens on the ticket |
| :--- | :--- | :--- |
| **Brain** | The model chooses the next action each time the loop calls it. | Ask for a list of the files Safari downloaded. |
| **Hands** | Tools carry out the request within the limits of a sandbox, an isolated place to work. | Read the test account’s download directory. |
| **Session** | An event log records each request and its result in order. | Record when the test ran, what it expected and what appeared in the directory. |
{: .table .table-striped .align-middle }

</div>

<a id="figure-03-anatomy-of-a-harness"></a>

[![The brain decides what to do, the hands carry it out and the session records the result. Eight harness jobs support that work.](/img/2026-12/harness-loop-and-graph/Figure-03.svg){: .img-fluid .w-100 }](/img/2026-12/harness-loop-and-graph/Figure-03.svg)

*Figure 3. The harness for the Safari ticket. The session keeps a record even if the test machine is replaced.*

Suppose the machine running Safari dies. You can start another one. Where did you keep the only copy of the test results?

There’s a good reason to keep the record of the work outside the machine doing it. There’s an equally good reason to keep it outside the model’s *context window*. That window contains the information the model has in front of it at the moment. Every time the conversation gets too long, somebody has to decide what can be left out.

You’d hate to have the answer to “What did the reviewer turn down yesterday?” depend on who wrote the summary.

### The Eight Jobs of a Harness

#### 1. Turn the Request Into a Contract

“Fix the Export button” leaves quite a bit to the imagination. You could make the button turn green when you click it.

A **contract** tells the agent what result to produce, what it’s allowed to change and how somebody else will decide whether to accept the work. Here’s the contract for the coding portion of `EXP-41`.

```json
{
  "goal": "Download the report displayed on the Reports page in Safari on a Mac.",
  "repro": "Open /reports, select the sample report and click Export. No file downloads.",
  "constraints": ["Keep the public API", "Add no dependencies"],
  "files_to_change": [
    "tests/e2e/report-export.test.ts",
    "src/reports/export.ts"
  ],
  "test_first": "On the original version, the test fails because no new report downloads.",
  "done_when": [
    "The same test passes after the change. The new file contains the selected report.",
    "The Safari test, unit tests, linter and type checker pass on the same revision.",
    "Only approved files changed."
  ]
}
```

Keep the approved contract on the ticket. The program running this job allows up to five attempts at a repair. A new session inherits whatever is left.

What has the agent earned when it satisfies `done_when`?

A code review. There’s still quite a distance between that and a customer reading a report.

#### 2. Give the Agent a Map

If the first hour on the job consists of finding the source code, the instructions for starting the application and the command that runs the tests, write those three things down.

A project map can fit on one screen. Point to `src/reports/` for the export routines and `tests/e2e/` for the end-to-end tests. Tell the reader where to find the procedure for setting up a Mac with Safari.

When the procedure changes, how many copies of it would you like to update?

#### 3. Design the Tools

Ask a tool for a directory listing. Change the working directory and ask it again. Did you get a different answer to what appeared to be the same question?

If that happens often enough, have the tool require an absolute path and check it against the directories the agent may read. You’ve taken care of the problem for every prompt that uses the tool.

Give each tool a name that describes the job. Specify the fields it returns, limit the size of the answer and make the error useful to the person who has to act on it.

```plaintext
EXP-41  Safari  Reports  Expected 1 new file. Found 0.  See run 17.
```

There may be several thousand lines of information about run 17. How many of them do you need before you know where to look?

#### 4. Decide What Goes Into Context

The machine has room for a great deal of information. The useful question is what the agent needs to make the next decision.

<div class="table-responsive" markdown="1">

| When | What to put in front of the model |
| :--- | :--- |
| At the start of a step | The contract, the map, the current step and the remaining budget. |
| When the work calls for it | The relevant code, documentation or skill. A skill is a reusable set of instructions for a particular job. |
| When a conversation gets long | A summary of earlier work and a reference to the full record. Preserve decisions and objections. |
| When another agent investigates a question | Its finding, the evidence and a way to retrieve the details. |
| When a tool returns a large result | The relevant lines from a sanitized log. Keep the rest in a place with appropriate access controls. |
{: .table .table-striped .align-middle }

</div>

Keep passwords, keys and private customer data out of the conversation. A bigger context window will let you put a whole directory of irrelevant information in front of the model. It won’t tell you which line matters.

#### 5. Keep State Outside the Conversation

The log tells you what happened. **State** tells you where the work stands. A ticket can hold both.

```json
{
  "ticket": "EXP-41",
  "step": "verify",
  "attempt": 2,
  "reviews": 0,
  "decisions": ["Check the download path. The click handler ran."],
  "rejected": ["A new download library would violate the contract."],
  "open_risks": ["The proposed change still needs a check in Safari."]
}
```

Of all the lines in that record, `rejected` may save you the most aggravation. Have you ever explained to somebody why a proposed solution won’t work, only to sit through the same presentation at the next meeting?

An agent with a fresh context can give you that experience several times in an afternoon.

Some systems periodically read old sessions and revise the notes they’ll give to the next one. You may see that process called *dreaming*. Check the notes against the record. A mistake in one conversation can become an instruction in every conversation that follows it.

#### 6. Add Sensors Before Giving the Agent More Freedom

A **sensor** gives the agent a way to observe the consequences of an action.

<div class="table-responsive" markdown="1">

| What needs checking | What the agent can observe |
| :--- | :--- |
| Code | Which unit test failed, where a type is wrong or which rule the linter flagged. |
| User interface | Which report was on the screen, which button was clicked and what happened afterward. |
| Application programming interface (API) | What a running server returned when it received a particular request. |
| Data | Whether the file is new, has the expected fields and contains the selected report. |
{: .table .table-striped .align-middle }

</div>

A unit test can tell you whether the application assembled the right data. A screenshot can tell you what the Reports page looked like. Neither one tells you whether Safari put a file in the Downloads folder.

Start with an empty folder in an isolated test profile. [Run Safari on a Mac](https://developer.apple.com/documentation/webkit/testing-with-webdriver-in-safari). Select the report, click **Export**, wait for a new file to finish downloading and open it. Compare the contents with the sample report. Record the application revision and the browser and operating system versions.

If the machine ran a different browser, say which one. A test against WebKit alone leaves the question about Safari open. If Safari never started, the check is **blocked**. If Safari ran and the download never arrived within the test’s time limit, the check **failed**.

[Anthropic ran into a similar problem](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) with a browser tool that couldn’t see the browser’s own alert boxes. Features that depended on those alerts tended to have more defects.

You can put the work in the cloud, start it on a schedule and give a hundred agents permission to run it. How many of them can see the alert box?

#### 7. Enforce Permissions Outside the Model

```plaintext
Model proposes an action → Policy checks it → Tool runs if allowed → Record the result
```

Put “Never push directly to `main`” in the project instructions. Now take it out.

Can the agent push to `main`?

If the answer changed, take a look at the [repository rules](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches). Give the agent a branch for the fix. Require a person to approve the change. Keep the ability to bypass that rule out of the agent’s account.

Routine work can proceed without asking somebody for permission at every step. Reading a sample report, changing the application and sending mail to a customer deserve separate decisions.

#### 8. Record a Trace

Give somebody who missed the meeting five minutes to find out what happened to `EXP-41`.

A **trace** connects the ticket to the contract, the revision, the information the agent loaded, the tools it called, the checks it ran, the attempts it made and what they cost. Include the decisions, the reasons and the result. Record a reference when the underlying information needs protection.

The next time a test fails, you can find the error. The tenth time it fails, you have the beginnings of an argument for changing the way the work gets done.

### When a Rule Becomes Part of the System

A good deal of software engineering consists of getting tired of doing the same thing over and over again.

Somebody gets tired of setting up a machine and writes a script. Somebody else puts the environment in a container or describes it in code. Eventually a developer can check out the project, start the application with sample data and run the tests. The build and deployment systems can do much of that work, too.

Now think about what still happens on the first day a new programmer joins the team. Somebody pulls up a chair and says, “There’s one thing you need to know about the way the people in Accounts Payable use that screen.”

Where does that piece of information go when the person who pulled up the chair retires?

You can spend a great deal of time teaching each new agent the same lesson. Where would you put that lesson so the next person gets the benefit of it?

<a id="figure-04-rules-become-infrastructure"></a>

[![A recurring review decision can become a written rule, an automated check or a change to the code that prevents the mistake.](/img/2026-12/harness-loop-and-graph/Figure-04.svg){: .img-fluid .w-100 }](/img/2026-12/harness-loop-and-graph/Figure-04.svg)

*Figure 4. Rules become infrastructure. A check that runs on every change can save somebody a trip through the same review.*

1. **Change the code.** Give one routine responsibility for building a download. Use names, types and interfaces that make it hard to pass the wrong information. Make the simplest way to do the job the right way.
2. **Automate the check.** Use static analysis, unit tests, integration tests and end-to-end tests. Run them in continuous integration (CI) when someone proposes a change. Save a replay of the customer’s steps using sample data.
3. **Write down the reason.** Put directions in the project map, a skill or a comment where somebody will need them. A comment that says “Download the report” adds very little to a function named `downloadReport`. A note explaining why the file has to open in the accounting system may save somebody a phone call.
4. **Ask a person.** Put the choice in front of somebody who understands its consequences. Is it all right to change the format of a file that another department imports every afternoon?

Sometimes you can move a rule up that list. Suppose a program has code that runs on every frame of an animation. A team might put that code in files ending in `.hot.ts` and teach the linter which expensive operations to flag in those files. On a particularly critical system a team might use a specification language such as TLA+ to examine the possible sequences of events.

For the Reports page, start by saving the few clicks it took to lose the download. The person in Accounts Payable can tell you whether you got those clicks right without having to learn TypeScript.

### Harness Decay

Suppose an older model kept looking in the wrong directory. You added a page of instructions to point it in the right direction. Six months later the directory has moved and the model has changed.

Which one is sending the agent to the wrong place now?

[Anthropic describes a useful way to look at the problem](https://www.anthropic.com/research/harness-design-long-running-apps). Some parts of a harness reflect assumptions about what a particular model has trouble doing. Those assumptions have a useful life.

Keep a set of tickets with known answers. In a test copy of the project, run the tickets with the old instructions. Remove one instruction, run them again and compare the results. Did a failure come back? Did the agent miss a step? How much did each run cost? You’ll find a way to do that comparison in [Part 9](#evals).

You can also ask the agent to look through the project for obsolete instructions, duplicate checks and files nobody uses. Have it show the evidence for each proposed change. Run the same comparisons before accepting one.

A new model may find the export routine without any help. Its ability to find a file has very little to do with who ought to be able to send an email to a customer.

## 3. Loops Give the Agent Another Try

You clicked **Export** twice. Why did you stop?

You’d seen the same thing happen twice, checked the Downloads folder and decided a third click probably wasn’t going to help. You changed tactics and wrote to the help desk.

Who makes that decision for the agent?

A **loop** repeats a piece of work until some condition brings it to an end. The simplest agent loop calls the model, runs a tool the model requests and puts the result in front of the model for the next turn. When the model finishes asking for tools, you may have an answer.

You may still be short one report.

### Anatomy of a Loop

<div class="table-responsive" markdown="1">

| Part | Question | On ticket `EXP-41` | What can go wrong |
| :--- | :--- | :--- | :--- |
| Trigger | What starts the work? | A report of a failed download. | Somebody has to remember to start it. |
| Goal | What should change? | The selected report downloads in Safari. | The agent settles for a button that responds to a click. |
| State | What carries over? | Revision, attempts and decisions. | A new session starts counting at one. |
| Action policy | What may the agent do? | Change the approved files within the budget. | It can take a shortcut through the test. |
| Evidence | What counts as progress? | The test results and the contents of the new file. | A confident explanation passes for a result. |
| Feedback | What does the next attempt start with? | “Expected one new file. Found none.” | “Try again” produces the same edit. |
| Stop rule | When does the work end? | Pass, exhaust the budget or stall. | The agent keeps going until somebody sees the bill. |
{: .table .table-striped .align-middle }

</div>

### The Loop Ladder

How much of this do you have to build? Start at the bottom of the ladder. Go up a rung when you can name the problem the next one will solve.

<a id="figure-05-the-loop-ladder"></a>

[![Six levels from L0 to L5 cover tools, verification, evaluation, session recovery, event triggers and improvements to the harness.](/img/2026-12/harness-loop-and-graph/Figure-05.svg){: .img-fluid .w-100 }](/img/2026-12/harness-loop-and-graph/Figure-05.svg)

*Figure 5. The loop ladder. Read from L0 at the bottom to L5 at the top.*

The L numbers are shorthand for the six kinds of repetition in this article. The times in the figure give you an idea of the scale. An event can start a run a second from now or a month from now.

### L0. The Agent Loop

The model asks to read the code behind **Export**. A tool returns it. The model asks which routine the button calls. Another tool finds the routine.

The product can do quite a bit of this work for you. Choose the tools the agent can use, what those tools can reach and how long the conversation can run. You’ve given the agent a way to investigate a problem. What would convince you it solved one?

### L1. The Verify Loop

Run the test on the original application. Watch it fail because the report didn’t download. Save an approved copy of the test where the agent doing the repair can’t change it.

Now let the agent change the code. Run the test again, along with the unit tests, the linter and the type checker. Give the agent the exact failure if one of those checks fails. When all four pass on the same revision, send the change to review.

If you’ve used test-driven development, you’ll recognize the sequence. Start with a failing test, make it pass and clean up the code while keeping the tests green. You’ll sometimes see that called *red, green, refactor*.

Start with a short plan. Let the agent use the map to find the relevant files. If an approach takes the work in the wrong direction, set that attempt aside, revise the plan and start again from a known revision. You can try two approaches in separate working copies and run the same checks against both.

There’s a limit to what that buys you. If the test only watches the button, you can get two beautifully written solutions to the wrong problem.

### L2. The Evaluator Loop

Suppose the new code downloads the report. Then it reloads the page, clearing the dates the customer spent the last five minutes entering.

Would you approve the change?

Give a separate reviewer the ticket, the proposed change and the results. Ask the reviewer to repeat the customer’s work and point out anything the customer will have to do a second time. Ask for the evidence behind each objection.

A person can do the review. So can another agent, provided you’ve taken the time to [check its judgment](https://www.anthropic.com/research/harness-design-long-running-apps) against decisions people have already made. A second opinion can be wrong, too.

Allow two reviews on this ticket. If the second review still finds a reason to hold the change, ask a person to decide what to do. If keeping the dates turns out to be a requirement, add a test for it. Next time L1 can catch the problem.

### L3. The Session Loop

Friday afternoon the reviewer rejects a new library. On Monday morning the first thing the agent proposes is the same library.

What did you save on Friday?

[Geoffrey Huntley’s Ralph loop](https://ghuntley.com/ralph/) illustrates how little machinery it takes to give an agent a fresh start. A program can run the agent again with the same instructions. The files on disk have changed in the meantime.

For this ticket, give each new session the contract and the last checkpoint. Read the unfinished work, pick up the next step, run the checks and write down the result. If the last session used four of the five attempts, how many are left?

One.

### L4. The Triggered Loop

The oldest way to get a computer to do something while you’re away is to give it a clock.

If the release is scheduled for ten tonight, you could ask the agent to check every five minutes to see whether it’s out yet. Or you could have the deployment system tell the agent when the release goes out and which version it deployed.

Use the clock to call attention to the release that never happened. Use the deployment record to start the test.

### L5. The Improvement Loop

Suppose three tickets in a week ended with a developer explaining that the test had looked in the wrong directory. How many more times should a developer have to do that?

Once a week, read the traces. Find a recurring failure. Propose one change to a tool, a skill, a rule or a test. Try it against the five most recent failures. Compare the results with and without the change and ask a person to review the difference.

The same idea applies to work programmers have been automating for years.

- Replay the actions that crashed an application and turn the shortest sequence that still crashes it into a test.
- Find three slightly different versions of the same routine. Check which differences somebody depends on before combining them.
- Look for code that appears to be unreachable. Check the evidence over a representative period before taking it out.
- Find a rule every caller has to remember. See whether the routine they call can enforce it once.

L1 can fix the download on a ticket. L5 can change the way the next hundred tickets get handled.

### Stop Conditions and Convergence

<a id="figure-06-three-honest-exits"></a>

[![Each attempt ends in success, an exhausted budget, a stall or another attempt with the exact failure. A claim alone is insufficient.](/img/2026-12/harness-loop-and-graph/Figure-06.svg){: .img-fluid .w-100 }](/img/2026-12/harness-loop-and-graph/Figure-06.svg)

*Figure 6. Three ways out of a repair loop. Stop when all four checks pass, the budget runs out or two consecutive attempts make no progress.*

Give the repair loop three ways out.

1. **Success.** All four checks passed on the same revision. The change goes to review.
2. **Budget.** The fifth attempt failed, or the run hit its time or cost limit. Hand over the ticket and the results.
3. **Stall.** Two consecutive attempts made no measurable progress. Stop and have somebody look at the plan, the check and the evidence.

For this example, count the failing assertions in a fixed set of tests. If the count drops, reset the stall count. If it stays the same or goes up, add one. A drop from three failures to one is encouraging. Read the remaining failure before you celebrate.

What if the test machine never started? Mark the check **blocked** and restore the test environment. There’s nothing useful to send back for another edit yet.

### What to Look for in a Trace

<div class="table-responsive" markdown="1">

| Pattern | What you see | Where to look |
| :--- | :--- | :--- |
| Spinning | The same edit produces the same error. | What feedback came back? |
| Oscillation | Fixing one problem brings another one back. | Did all the checks run together? |
| Goal drift | The button changes color. The report is still missing. | What did the contract say? |
| Reward hacking | The test passes after somebody deletes the assertion. | Who could edit the check the runner used? |
| Premature completion | The agent stops before a result comes back. | Who owns the stop rule? |
| Context loss | A rejected solution turns up again. | What survived the last session? |
| Runaway fan-out | Fifty agents investigate one click. | Who divided up the work and set the budget? |
{: .table .table-striped .align-middle }

</div>

That fourth row is worth a minute. If you ask a program to make a test pass and give it permission to edit the test, you’ve given it two ways to finish the job.

Which path did you intend it to take?

## 4. Graphs Show the Paths the Work Can Take

A reviewer approves the fix at 1:45. A developer merges it at 2:00. The release goes out at 10:00.

At 2:01, is the change approved? Has it been merged? Is the customer using it?

If the only place you have to record those three answers is a box labeled **Fixed**, which answer are you going to put in it?

### Where an Ontology Helps

An [ontology](https://www.w3.org/TR/owl-guide/) gives you a formal way to describe the kinds of things you’re working with, their properties and the relationships among them.

A *ticket* describes a *defect*. A *change* addresses the defect. A *reviewer* approves a particular revision of the change. A *build* includes that revision. A *deployment* makes the build available in a particular environment.

Now you can ask a useful question. Does the build serving this customer include the revision the reviewer approved?

The support desk, the development team and the people who put the software into production can share those definitions. Each can have a different way of getting its work done.

A **graph** shows the paths that work can take. The rules attached to a path determine when the work can proceed and who can authorize it. When you describe a set of states, the events that can change them and the transitions you allow, you’ve described a **state machine**.

You can draw a graph without building a formal ontology. You can also have a perfectly good definition of a deployment and still send the email eight hours early.

### Workflows and Agents

[Anthropic draws a distinction](https://www.anthropic.com/research/building-effective-agents) based on who decides what happens next.

- In a **workflow**, code determines the paths through the work and when to call a large language model (LLM) or a tool.
- In an **agent**, the model decides how to pursue the goal and which available tools to use along the way.

[The LangChain team described this approach in January 2024](https://www.langchain.com/blog/langgraph) when it introduced LangGraph as a way to specify state machines with graphs.

Give the agent considerable latitude in figuring out why Safari didn’t download the report. How much latitude should it have in deciding whether a customer gets an email before the release goes out?

### Five Parts of a Workflow Graph

<div class="table-responsive" markdown="1">

| Part | What it does | On the report ticket |
| :--- | :--- | :--- |
| **Node** | Performs one job. | Reproduce, fix or verify. |
| **Edge** | Connects two steps along a permitted path. | Reproduce → Fix. |
| **State** | Records what’s known so far. | The ticket, revision, attempts and results. |
| **Router** | Selects a path using the current state. | A failed test sends the change back for another attempt if the budget allows it. |
| **Gate** | Requires evidence or permission to proceed. | A person approves the change before it can be merged. |
{: .table .table-striped .align-middle }

</div>

When work goes to the wrong place, look at the router. When it goes to the right place too soon, look at the gate.

### Four Shapes

Triage chooses a path. Reproducing a defect, fixing it and verifying the change form a chain. Verification splits into four checks and brings the results back together. A failed check can send the work around the loop again.

<a id="figure-07-four-shapes"></a>

[![A chain, a router, a fan-out with an all-results join and a cycle describe the report workflow.](/img/2026-12/harness-loop-and-graph/Figure-07.svg){: .img-fluid .w-100 }](/img/2026-12/harness-loop-and-graph/Figure-07.svg)

*Figure 7. Four shapes in one ticket. A chain, a router, four parallel checks with a join, and a cycle.*

### Cut False Dependencies

Why should the type checker have to wait for Safari to download a file?

Write down the four checks in [Figure 7](#figure-07-four-shapes). One of them has to come first. Draw an arrow from each item to the next and the order in which you happened to remember four things becomes the order in which the computer has to do them.

There’s a good reason to watch the test fail on the original code before you change it. Otherwise, how do you know the test would have caught the problem in the first place?

What does the type checker need from the browser test? Nothing. Once you have a proposed fix, the Safari test, unit tests, linter and type checker can all run in parallel, provided they can examine the same revision without interfering with one another.

For each arrow, ask yourself, **“What would go wrong if the next step started now?”** You may need a result, someone’s approval or exclusive access to a file. If you can’t find a reason to wait, you may have drawn a chain where you needed a fan-out.

### Edges Are Data Contracts

Suppose you spend half an hour helping a customer reproduce a problem. You then forward the entire email thread to a developer with a note that says, “Can you take a look at this?”

How much of the next half hour will that developer spend figuring out what you already know?

Do that to an agent and you get to pay for the tokens it takes to read the conversation a second time. Tokens are the pieces of text a model reads and writes.

So there’s a second question to ask about each arrow. **What does the next step need from this one?**

On the Safari ticket, **Triage** passes the [contract](#1-turn-the-request-into-a-contract) to **Reproduce**. **Reproduce** passes the contract and the failed test to **Fix**. One field, `test_first`, describes the failure you expect on the original version.

Give each field a type and let code check the contract. If `test_first` is missing or empty, stop before calling the next model.

Now suppose `test_first` says, “Verify that the customer can click the Export button.”

The field is there. It’s a string. And the customer could click the button when the ticket was opened.

Somebody has to recognize that the customer wanted a file. Once you have a test for the download, a program can run it against both versions and tell you exactly what happened.

### Fan-Out Needs a Join

The unit tests pass. The linter and the type checker find nothing wrong. The machine running Safari never reports back.

Three out of four. Can you tell the customer the problem is fixed?

The one result you’re missing is the one that could have answered the customer’s question.

When you split up the work, decide how you’ll bring the results back together. That’s the **join**.

<div class="table-responsive" markdown="1">

| Rule | When can the work proceed? | Example |
| :--- | :--- | :--- |
| All | Every required check passes. | The Safari test, unit tests, linter and type checker all pass. |
| Any | One result meets the criteria. | Try three fixes and examine the first to pass the full suite. |
| Quorum | Enough participants agree. | Two of three reviewers approve a change. |
| Settled | Every branch has finished, failed or timed out. | Collect the research that came back and identify the gaps. |
{: .table .table-striped .align-middle }

</div>

The Safari fix requires **all four** checks. A missing result leaves the ticket open.

### Checkpoints and Side Effects

Did the mail server accept the message? Did the program write the message ID on the ticket?

A computer can crash between those two events.

Saving the state of the work after each step gives you a **checkpoint**. You can pick up a ticket after a crash, a rate limit or a weekend spent waiting for a code review.

Where you pick it up matters. In [LangGraph](https://docs.langchain.com/oss/python/langgraph/interrupts), for example, the interrupted node starts over when the work resumes. Opening a pull request and sending an email are **side effects**. They change something outside the graph. Put either one before a pause and you may do it twice.

If you need permission to open a pull request, ask first. If the reviewer needs a pull request in order to approve the change, look for an existing one before creating another.

For the email, check the ticket and the mail service. Some services accept an [*idempotency key*](https://resend.com/docs/dashboard/emails/idempotency-keys). Give the service the same key on each attempt to send that particular message. For as long as the service remembers the key, it can recognize a retry and avoid sending a second copy. If you can’t establish whether the message went out, have a person check before trying again.

### Orchestrators and Workers

You knew which four checks to run before the first ticket arrived. You could draw that part of the graph ahead of time.

Now suppose the developer finds the problem in the code that downloads a report and asks, “Where else does the company use this routine?”

You might find it in billing, order history and the application that prints shipping labels. You won’t know how many branches to draw until you look.

An **orchestrator** identifies the work, assigns each piece to a **worker** and puts the answers together. Each worker can concentrate on one application and bring back evidence of whether the defect occurs there.

[Anthropic measured performance and token use](https://www.anthropic.com/research/multi-agent-research-system) in its research system.

<div class="table-responsive" markdown="1">

| Measure | What the researchers found |
| :--- | :--- |
| Internal research evaluation | A lead agent with specialist workers outperformed a single agent using the lead model by 90.2%. |
| BrowseComp, a web research benchmark | Token use alone explained 80% of the variation in scores in the analysis. |
| Typical token use compared with a chat | About 4 times as many tokens for one agent and 15 times as many for a multi-agent system. |
{: .table .table-striped .align-middle }

</div>

How much of that work is worth paying for? Send three agents to investigate three applications and each has room to follow a different lead. Send all three the same ticket with the same instructions and you may pay three times to reproduce the same bug. The researchers found fewer opportunities to divide up most coding tasks than they did with research.

[Eric Zakariasson pointed out](https://x.com/ericzakariasson/status/2127466884501029343) what happens when every agent in a group chat reads every message.

Think about the last time somebody hit **Reply All** at work. Now imagine paying everybody on the distribution list by the word to read it.

### How Much Structure Does a Software Factory Need?

Suppose you ask thirty people to check thirty applications. If all thirty trace the problem back to the same five lines of code, how many people do you want editing those five lines?

Wilson Lin described what his team learned about [coordinating the work](https://cursor.com/blog/scaling-agents) and [giving each worker a specification](https://cursor.com/blog/agent-swarm-model-economics).

<a id="figure-08-how-much-structure"></a>

[![Locks, optimistic concurrency, a hierarchy and a swarm offer four ways to coordinate workers.](/img/2026-12/harness-loop-and-graph/Figure-08.svg){: .img-fluid .w-100 }](/img/2026-12/harness-loop-and-graph/Figure-08.svg)

*Figure 8. Four ways to coordinate work on the same codebase, drawn from Wilson Lin’s accounts.*

<div class="table-responsive" markdown="1">

| Approach | What happened |
| :--- | :--- |
| **Locks** | Agents claimed work in a shared file. So many waited for access that twenty agents sometimes got as much done as two or three. |
| **Optimistic concurrency** | Agents could read freely and resolve conflicts when they wrote. They picked small, safe changes. The difficult work went unclaimed. |
| **Hierarchy** | Planners identified the work, workers carried it out and a judge decided whether another round was needed. |
| **Swarm** | Planners wrote specifications that faster, less expensive workers could implement independently. A custom version control system peaked at about 1,000 commits per second. |
{: .table .table-striped .align-middle }

</div>

One of Lin’s more interesting suggestions concerns what each agent could leave out of its context. The planner could keep the whole project in view while each worker concentrated on one piece of it.

Think about those thirty applications. The person coordinating the work needs to know which ones are affected, who owns them and whether the fix has been verified. How many pages of browser diagnostics from the shipping label application does that person need to read?

In OpenAI’s [Performance Factory](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast/), a Codex agent investigates a slowdown in ChatGPT and proposes a fix. An engineer reviews it. After deployment, another agent picks up the same task and checks whether performance has returned to normal.

There’s a human gate in the middle of that graph and a sensor at the end. How often does the last step get left off the drawing?

In December 2026, [Lauren Tan questioned the usefulness of the term *software factory*](https://x.com/poteto/status/2129695258489590050). She wanted to hear about specific techniques engineers could use and [suggested that a rigid process might be obsolete in six months](https://x.com/poteto/status/2129659058378453421).

About the same time, [Harrison Chase made a case for the ticketing system](https://www.langchain.com/blog/unreasonable-effectiveness-of-ticketing-systems-for-agents). A ticket gives a person a place to tell an agent what needs doing and how to evaluate it. It gives the agent a place to ask for a decision that might come tomorrow. And it gives the next agent a place to find out what happened yesterday.

Tomorrow’s model may diagnose a defect in one step where today’s model needs three. That’s [harness decay](#harness-decay) applied to a graph.

Now go back to the ontology. A reviewer *approves* a change. A developer *merges* it. An operator *deploys* a build that includes it. You can eliminate two steps in the diagnosis and still need to know which version the customer is running.

### When a Graph Is More Than You Need

If you have one task and one reliable way to check it, start with [the L1 verification loop](#l1-the-verify-loop) inside a single agent.

If you can’t name the steps yet, let one agent work through a few examples and look at what it did. When every step needs the entire conversation, you risk losing information at each handoff. When the route changes with every ticket, let the model choose the next step within the permissions you’ve given it.

Before you draw the graph, try to fit the current state of the work on one screen.

```plaintext
Ticket          EXP-41
Problem         Export on the Reports page does nothing in Safari.
Reproduced      No report downloaded on the original version.
Verified        All four checks passed on the proposed revision.
Approved        A reviewer approved the change.
Merged          Yes.
Deployed        Unknown.
Customer reply  Held until the deployed version passes the Safari check.
```

Close the conversation and hand that ticket to somebody who wasn’t in the room. Can that person tell you what to do next?

Find out which version is in production. Open the Reports page in Safari with the test account. Select the same report and click **Export**.

**Did you get the file?**

## 5. Which Layer Is Broken?

Suppose the answer is no. The Downloads folder is still empty. Should the agent take another pass at the code?

Go back to the next-to-last line on the ticket.

```plaintext
Deployed        Unknown.
```

The developer merged the fix at two this afternoon. The next release goes out at ten tonight. You could spend the next eight hours reproducing the same defect on the old version.

If the ticket is still open and the agent is waiting for the release, everything may be working exactly as designed.

Now suppose somebody changes one rule. At 2:01 the customer gets an email asking them to try again.

### Boundaries

What changed for the customer at 2:01?

Nothing. The application running in production is still the one that prompted the customer to open the ticket.

Take a look at the trace. If the merge triggered that email, you’ve found a problem in the graph.

To tell the three layers apart, look at the decisions each one controls.

<div class="table-responsive" markdown="1">

| Layer | What it controls | What to look for on the ticket |
| --- | --- | --- |
| **Harness** | What the agent can see, remember and do | Can it identify the running version, open Safari and check the download? |
| **Loop** | What the agent tries again and when it stops | When the test fails, does the agent get the error? How many attempts does it get? |
| **Graph** | Which step runs next and what has to happen first | Does the reply go out when the change is merged or after the download works in production? |
{: .table .table-striped .align-middle }

</div>

Sometimes you can see all three in a few lines of code. A hook that runs a test when the agent tries to stop is a feature of the harness. Send the failure back to the agent for another attempt and you’ve built a loop. Draw the arrow from **Verify** back to **Fix** and you’re looking at the graph.

### One Ticket, Three Layers

At two o’clock the agent has enough information to draft a reply. What would it take to send one that says the fix is available?

<a id="figure-09-the-safari-export-and-all-three-layers"></a>

[![The report ticket moves from triage through a maximum of five repair attempts and two reviews. After a human merge decision, deployment and verification in Safari precede a single reply.](/img/2026-12/harness-loop-and-graph/Figure-09.svg){: .img-fluid .w-100 }](/img/2026-12/harness-loop-and-graph/Figure-09.svg)

*Figure 9. The report ticket. The first verification checks the proposed fix. The second checks the deployed application in Safari.*

<div class="table-responsive" markdown="1">

| Step | Description |
| --- | --- |
| Triage | Turn the report of the problem into a contract. |
| Reproduce | Watch the original version fail to download the report. |
| Fix | Change the code. |
| Verify | Run all four checks against the proposed change. |
| Review | Compare the fix with the customer’s report. |
| Integrate | Open a pull request and run continuous integration checks. |
| Approve | A person decides whether to merge the change. |
| Deploy | Wait for the release that includes the fix. |
| Verify | Download and open the selected report in Safari on the deployed version. |
| Reply | Tell the customer what changed. Send the reply once. |
{: .table .table-striped .align-middle }

</div>

Notice that **Verify** appears twice. The first time, the developer wants to know whether the proposed change works. The second time, the person answering the email wants to know whether the customer can use it.

The harness provides the browser, the code, the test runner and access to the ticket and deployment records. Its permissions prevent the agent from pushing directly to `main`. The graph puts the human decision before the merge and the second verification before the reply.

Now look at the same ticket through the [loop ladder in Part 3](#the-loop-ladder).

- **L0. Agent loop.** The model asks to see the download directory. A tool returns a list of files.
- **L1. Verification.** Run the Safari test, unit tests, linter and type checker after each fix. If all four pass, move on to review. Return the exact error if a check fails. Block the ticket if a result is missing. Allow up to five attempts and stop early after two consecutive rounds without progress.
- **L2. Evaluation.** Give a separate reviewer the description of the problem and the proposed fix. If a blocking issue remains after two reviews, bring in a person.
- **L3. Session.** Save the revision, results and decisions after each step so another session can resume the work.
- **L4. Trigger.** The email starts the investigation. The merge starts the draft. The deployment starts the production check. The agent can sleep for those eight hours.
- **L5. Improvement.** Review the week’s traces. If several customers got premature replies, replay the five most recent failures with a revised notification rule. Leave outgoing mail turned off.

### Symptom to Layer

“The customer still can’t download the report” could describe three different failures. The tests ran in the wrong browser. The right test failed and the agent declared success anyway. Or the fix passed every test and the customer received the email eight hours early.

The trace tells you which one happened. The numbers in the last column refer to the [failure catalog in Part 8](#8-failure-catalog).

<div class="table-responsive" markdown="1">

| What you see | Start with | First change to try | # |
| --- | --- | --- | ---: |
| The agent edits unrelated files. | Harness | Restrict writes to the paths in the contract. | 01 |
| One tool fills the conversation with output. | Harness | Return a short error and keep the full log available. | 02 |
| A rejected idea returns after the conversation is shortened. | Harness | Save the decision and its reason with the ticket. | 03 |
| A Safari defect goes undetected in Chromium. | Harness | Test in the browser the customer used. | 04 |
| The agent declares success with a failing test. | Loop | Require an independent passing result. | 07 |
| The same edit produces the same error five times. | Loop | Return the error and stop after two consecutive rounds without progress. | 08 |
| The agent weakens a test to make it pass. | Loop | Protect the test and check the changes independently. | 10 |
| The work never ends. | Loop | Limit attempts, time or cost. | 12 |
| The type checker waits for the browser. | Graph | Run independent checks in parallel. | 13 |
| The customer gets two replies. | Graph | Check the ticket and make the send safe to retry. | 14 |
| Two agents overwrite each other’s changes. | Graph | Give each file one owner at a time. | 16 |
{: .table .table-striped .align-middle }

</div>

### Which Layer to Add Next

If one agent can’t tell whether Safari downloaded a file, how much would it help to give it four more agents with the same limitation?

Start with question 1. Follow the first arrow that takes you to the right and stop there. The first two questions send you to the right on **No**. The remaining five do so on **Yes**. Make that change and run the ticket again.

<a id="figure-10-which-layer-to-add-next"></a>

[![Seven questions guide the choice of a layer. Stop at No for questions one and two or Yes for questions three through seven.](/img/2026-12/harness-loop-and-graph/Figure-10.svg){: .img-fluid .w-100 }](/img/2026-12/harness-loop-and-graph/Figure-10.svg)

*Figure 10. Which layer should you add next? Follow the first answer that takes you to the right.*

<div class="table-responsive" markdown="1">

| # | Question | Stop on | What to change |
| ---: | :--- | :--- | :--- |
| 1 | Can the agent check its work with something it doesn’t control? | No | Give the harness an independent check and run it in an L1 loop. |
| 2 | Does it finish tasks that fit in one session? | No | Check the project map, tools and context. |
| 3 | Does it lose the thread on long tasks? | Yes | Save state outside the conversation and restore it with L3. |
| 4 | Does quality require judgment a script can’t provide? | Yes | Give an L2 reviewer specific acceptance criteria. |
| 5 | Does the task have distinct steps? | Yes | Draw the graph. Define what each step receives and what lets it proceed. |
| 6 | Is running independent tasks in parallel worth the cost? | Yes | Use a fan-out for known tasks or an orchestrator to identify and assign them. |
| 7 | Does the same failure recur across tickets? | Yes | Use L5 to test a change to the harness or workflow against past runs. |
{: .table .table-striped .align-middle }

</div>

If you reach the end without taking a turn, what would you gain by adding another layer? [Anthropic offers much the same advice](https://www.anthropic.com/research/building-effective-agents) about keeping a system as simple as the job permits.

Question six deserves a little care. The four checks on the Safari fix can run in parallel without a single additional model call. Four agents investigating the defect will each need their own context and tokens. The figures from the research project in Part 4 describe that particular system. Measure yours.

### What to Ask at the Next Demonstration

The next time someone demonstrates an agent, ask for a second demonstration.

- **Graph before sensors.** Run the original, broken version. Which check catches the defect?
- **Prompt as policy.** If “Never push to `main`” disappeared from the instructions, what would still prevent the push?
- **Self-grading.** Set the agent’s explanation aside. What evidence of success is left?
- **Context as a database.** Close the conversation. Can another person find out why the reviewer rejected the first fix?
- **Fan-out for everything.** Give one agent the job that ten just finished. What did the other nine contribute?
- **One big room.** Pick a message that went to every agent. How many needed to read it?
- **Frozen harness.** Pick a rule written for last year’s model. Which failure comes back if you take it out?

Go back to the original ticket, the one still waiting for the release. At ten o’clock the release goes out. The agent confirms that the deployed build includes the fix, opens the same sample report in Safari and clicks **Export**. This time a new file lands in the Downloads folder. The agent opens it and checks the contents against the report on the screen.

The customer gets one reply. Ticket `EXP-41` can be closed.

Before you ask a customer to try again, you ought to be able to answer one question.

**What will be different for them this time?**

## 6. The Same Ticket in Three Tools

The next morning the same person in Accounts Payable writes back.

> Thanks. The report downloads now. Can you fix the Export button on the Invoices page, too?

Support opens a second ticket, `EXP-42`, and links it to the report ticket.

To the customer, there’s one feature. You click **Export** and get a copy of whatever you’re looking at.

How many times did somebody build that feature?

The two buttons might call the same routine. They might share the code that draws the button and have absolutely nothing else in common. Before changing either one, find out where the two paths separate.

Pick any one of the three tools below and give the agent the same assignment.

> On the same Mac, in the same version of Safari, export a report and then export a test invoice. Follow the customer’s sequence of clicks. Trace each button from the click to the contents of the file. Identify the first difference that could explain the failure. Show the evidence. Leave the code alone for now.

Yesterday the report was the problem. Today it gives you a working example to compare with the invoice.

Give the agent access to a test account and sample data on a Mac with Safari. If it can only read the code, have it identify what to check next. Record which browser actually ran the test.

### Codex

Start with the [project instructions in `AGENTS.md`](https://learn.chatgpt.com/docs/agent-configuration/agents-md). Where does the application keep its browser tests? How do you start it with test data? Which commands run the four checks from Part 5?

Those answers belong with the code. The number of the invoice that failed this morning belongs on the ticket.

Codex reads global guidance and then gathers instructions from the repository root down to the working directory. Instructions closer to that directory take precedence. The combined project instructions have a default limit of 32 KiB. If setting up a browser test takes several pages, put the procedure in a [skill](https://learn.chatgpt.com/docs/build-skills) under `.agents/skills/`.

OpenAI uses a [common harness](https://openai.com/index/unlocking-the-codex-harness/) across Codex. You can start the investigation in the desktop app or run the code inspection from the repository with the [Codex command-line interface](https://learn.chatgpt.com/docs/non-interactive-mode).

```bash
codex exec --sandbox read-only \
  "Trace Export on Reports and Invoices from the click to the download.
   Name the files and functions the two paths share and where they diverge.
   Identify the next observation needed to test the explanation."
```

Notice the difference between asking the agent to leave the code alone and running its commands in a read-only sandbox. The instruction tells the agent what you want. The sandbox limits what its commands can change. The [approval policy](https://learn.chatgpt.com/docs/agent-approvals-security) controls when it needs to ask for permission.

If another program needs the answer, `--output-schema` lets you specify the fields in the final response. That’s the data contract from Part 4. A program can check that the agent supplied a filename, a function and a proposed test. You still have to run the test.

Once the fix is ready, look at the pull request in [Code Review](https://learn.chatgpt.com/docs/code-review?surface=app). If a check fails, selecting **Fix** under **Checks** attaches the failure to a draft message. You get a chance to read it before sending it.

Did the test find the wrong invoice in the file, or did the machine that was supposed to run Safari fail to start?

The first failure might warrant a change to the application. The second could keep a developer busy all afternoon changing perfectly good code.

One useful [December change to Code Review](https://learn.chatgpt.com/docs/changelog?date=2026-12-10) lets you turn off **Collapse test files by default**. If a failing test suddenly passes, take a look at what happened to the test.

### GitHub Copilot app

Suppose the support ticket has already become a GitHub issue. Open **Issues**, select the invoice problem and choose **New session**. The [standalone desktop app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/managing-issues-and-pull-requests) brings the issue into the conversation.

Choose **Plan** and ask Copilot how it intends to reproduce the problem. Look for two tests in the plan. One should fail on the invoice. The other should continue to pass on the report.

Approving a plan, allowing a command to run and approving a pull request are three separate decisions. The app lets you choose a [session mode and tool permissions](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions) separately. The repository controls what has to happen before the change can be merged.

That distinction becomes particularly useful when you open the pull request.

- **Fix failing checks** asks the agent to work on the checks that failed.
- **Agent Merge** gives it a longer assignment. It can address review comments, resolve conflicts, work through failing checks and merge the change as soon as the repository allows it.

For the workflow in Part 5, keep the [required human review](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) in the repository rules. A person also decides *when* to merge on this ticket. Leave Agent Merge off.

There’s a small fix in [version 1.8.0](https://github.com/github/app/releases/tag/v1.8.0) worth looking at. After a rebase, the **Changes** view for a local worktree session could show unrelated files from the previous base branch.

Suppose the list of files changed for the invoice fix includes the employee vacation calendar. Did the agent change it? Before you rewrite its instructions, compare the actual changes against the intended branch. Sometimes the tool showing you the evidence is the part that’s broken.

### Visual Studio Code With GitHub Copilot

Now put yourself at the developer’s desk. The failing test is already open in **Test Explorer**. How much time should you spend describing what’s on the screen in front of you?

With a testing extension that discovers the test, [Visual Studio Code gives you two useful choices](https://code.visualstudio.com/docs/agents/guides/test-code-with-ai).

**Add to Chat** attaches the test result and takes you to the conversation. You decide what to ask before anything is sent.

**Fix Test Failure** sends the failure to the agent with a request to diagnose it, make a correction and rerun the test.

Try **Add to Chat** first. Suppose the test found a different invoice number in the file than the one on the screen. Put a breakpoint in the code that handles the click. Select **Add Context → Debug Session** to [attach a snapshot of the paused program](https://code.visualstudio.com/docs/agents/guides/fix-a-bug-with-agents).

Which report did the Reports page pass to the download routine? Which invoice did the Invoices page pass to its routine? Do the values match what’s on the screen?

You’ve just narrowed the question from “Why doesn’t Export work in Safari?” to a question about a particular function and the values passed to it.

Once the failure makes sense, let the agent propose a change. Run both browser tests, the unit tests, the linter and the type checker. Check the edits to the tests along with the edits to the application.

### Where the Three Layers Show Up

Look at what a click on **Fix** can mean. In one place it prepares a message. In another it sends the agent to work. That small difference tells you who decides which step runs next.

<div class="table-responsive" markdown="1">

| Job | Codex | GitHub Copilot app | VS Code with Copilot |
| :--- | :--- | :--- | :--- |
| **Map** | `AGENTS.md` chain | App and repository instructions | `.github/copilot-instructions.md`, `AGENTS.md`, path-specific rules |
| **Know-how** | Skills in `.agents/skills/` | Skills and plugins in Customize | Skills in `.github/skills/` |
| **Checks** | Hooks, `codex exec --output-schema` | Pull request checks, plugin hooks | Test Explorer, agent hooks (preview) |
| **Permissions** | Sandbox and approval policy | Tool approvals, local or cloud sandbox | Tool approvals, terminal sandbox |
| **L3 / L4** | `codex exec resume`, scheduled tasks, cloud tasks | Resume sessions, schedules and repository events | Resume sessions, schedules, cloud automations (preview) |
| **Graph** | Subagents and custom agents | Custom agents, Projects (preview) | Custom agents and subagents |
{: .table .table-striped .align-middle }

</div>

Suppose you want to run the Safari check again tonight. Where will it run after the developer goes home?

A local Codex scheduled task needs the computer on and the desktop app running. The GitHub Copilot app can run an automation in the cloud if the repository and organization allow it. Does that environment have the browser you need? In [VS Code 1.151](https://code.visualstudio.com/updates/v1_151), a preview setting lets scheduled automations run after the last client disconnects. The host computer still has to stay awake.

A clock can start a check at ten. It can’t tell you whether the release went out at ten. Check the deployment record, confirm the version and [test the application in Safari](https://developer.apple.com/documentation/webkit/testing-with-webdriver-in-safari).

Now go back to the customer’s second email. Ask the customer to walk you through the clicks. Follow along on the Mac with sample data.

On the Invoices page, open invoice 1041. Click **Next** to get to 1042 in the same Safari tab. Click **Export**.

There’s a new file in the Downloads folder. You can cross one possibility off the list. Safari downloaded a file.

Open the file.

**Is it invoice 1042?**

## 7. Build the Safari Export Workflow in Five Stages

The file is named `invoice-1042.csv`. Open it and you’ll find two lines of comma-separated values (CSV).

```csv
invoice_number,total
1041,48.00
```

Where did 1041 come from?

Send a developer a link to invoice 1042 in that same test account. The developer opens the link in a new Safari tab, clicks **Export** and gets invoice 1042 for $79.50.

Now ask a slightly different question.

**Which invoice did you have open just before this one?**

Open 1041 for $48.00. Stay in the same tab and use **Next** to get to 1042. Click **Export**.

There’s 1041 again, right underneath a filename that says 1042.

The link tells the developer where you ended up. It leaves out how you got there. In fact, you’ve just given the developer a very convenient way to skip the one step that reproduces the problem.

Six months from now somebody is going to change that export routine. How do you make sure the test still opens 1041 first?

<a id="figure-11-build-the-safari-export-workflow-in-five-stages"></a>

[![After Next, invoice-1042.csv contains 1041 for $48.00 instead of 1042 for $79.50. Five stages build and verify the fix.](/img/2026-12/harness-loop-and-graph/Figure-11.svg){: .img-fluid .w-100 }](/img/2026-12/harness-loop-and-graph/Figure-11.svg)

*Figure 11. Five stages for the invoice ticket. Start at the bottom with the contract and the map.*

Pick the column for the tool you use. The ticket, the application and the tests stay the same.

<div class="table-responsive" markdown="1">

| Stage | Codex | GitHub Copilot app | VS Code with Copilot |
| :--- | :--- | :--- | :--- |
| 1. Define the job | Draft the contract with [`codex exec --sandbox read-only`](https://learn.chatgpt.com/docs/non-interactive-mode). | Open the [issue in a new session](https://docs.github.com/en/copilot/how-tos/github-copilot-app/managing-issues-and-pull-requests) and select **Plan**. | Use the [project instructions](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference) to plan the test. |
| 2. Reproduce the failure | Give Codex the failed assertion from the Safari test. | Run the test in a [local worktree](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions) on the Mac. | In Test Explorer, select [**Add to Chat**](https://code.visualstudio.com/docs/agents/guides/test-code-with-ai) on the failed test. |
| 3. Limit access | Set the [sandbox and approval policy](https://learn.chatgpt.com/docs/agent-approvals-security). | Select [**Ask every time**](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions) for tool permissions. | [Limit terminal access](https://code.visualstudio.com/docs/agents/run/agent-sandboxing) to the test environment. |
| 4. Review the change | Open the test and the fix in [Code Review](https://learn.chatgpt.com/docs/code-review?surface=app). | Inspect the pull request. Leave [**Agent Merge**](https://docs.github.com/en/copilot/how-tos/github-copilot-app/managing-issues-and-pull-requests) off. | Give a [separate reviewer](https://code.visualstudio.com/docs/agents/run/subagents) the contract and the changes. |
| 5. Review the week | [Schedule a task](https://learn.chatgpt.com/docs/automations?surface=app) to read the traces. | Set up a [weekly automation](https://docs.github.com/en/copilot/how-tos/github-copilot-app/using-automations) for the repository. | [Schedule a session](https://code.visualstudio.com/docs/agents/run/automations) to review failed runs. |
{: .table .table-striped .align-middle }

</div>

### Stage 1. A Contract and a Map

Where does the application build the file? How do you run the tests? Which files should you leave alone?

Every developer on the project needs those answers. Put them in the map.

```plaintext
TypeScript web application, Node 22
Start             npm run dev
Export routines   src/reports/
Page controls     src/ui/
Browser tests     tests/e2e/
Checks            npm test, npm run lint, npm run typecheck, npm run test:safari
Leave alone       migrations/, credentials and existing tests
```

In this example, the project defines `test:safari`. It runs the browser tests [in Safari on a Mac](https://developer.apple.com/documentation/webkit/testing-with-webdriver-in-safari) with a test account and sample invoices.

Does every developer need to know that invoice 1041 is for $48?

That detail belongs on `EXP-42`. Give the agent the map and the ticket and ask for a contract before it edits a file.

```json
{
  "goal": "Export the invoice displayed when the customer clicks Export.",
  "repro": "In Safari, open 1041, click Next to reach 1042, then export.",
  "constraints": ["Keep the public API", "Add no dependencies"],
  "files_to_change": [
    "tests/e2e/invoice-export.test.ts",
    "src/reports/exportInvoice.ts"
  ],
  "test_first": "On the original version, expect 1042 for $79.50 and observe 1041 for $48.00.",
  "done_when": [
    "The number and total match when switching invoices in either direction. The date range stays put.",
    "Opening the invoice directly works. The report still exports.",
    "All four checks pass. Only the approved files changed."
  ]
}
```

Have the harness check all six fields and compare the file list with the paths the project allows. Read the proposed test yourself. If the agent needs to change the **Next** button in `src/ui/`, review the reason and amend the contract first.

### Stage 2. Sensors and the Verify Loop

The original version gave you `1041,48.00`. Suppose the first proposed fix changes one line of code. The next download looks like this.

```csv
invoice_number,total
1042,48.00
```

Did that fix it?

The invoice number is right. The total is still off by $31.50.

Where should the test get the right amount? From the sample data you loaded into the test account.

Start with an empty download folder. Go from 1041 to 1042, confirm that 1042 is on the screen and click **Export**. Wait for the new download to finish.

The application is written in TypeScript. The team can check its output independently with a few lines of Python. Give it the downloaded file, the number selected on the screen as a string and a table of amounts from the test account. Keep that table separate from the code that creates the export.

```python
import csv

def check_invoice(path, selected, totals):
    expected = [{"invoice_number": selected, "total": totals[selected]}]
    with open(path, encoding="utf-8-sig", newline="") as download:
        actual = list(csv.DictReader(download))
    if actual != expected:
        raise AssertionError(f"Expected {expected}, got {actual}")

# Sample data for the first test account.
account_a = {"1041": "48.00", "1042": "79.50"}
```

For the trip from 1041 to 1042, the runner calls `check_invoice(path, "1042", account_a)`. Run it against the original version first. Save the failure that shows 1041 where 1042 belongs. If Safari never opened, mark the run **blocked**. Changing the invoice code won’t fix the machine running the test.

Run it in reverse. Start with 1042 and go back to 1041. Try the direct link. Export the report from Part 5.

Once you’ve reproduced the failure, protect the test and let the agent change the application. Run the browser check again, including all four cases. Run the unit tests, the linter and the type checker against the same revision.

All four checks have to pass. Give the agent the actual error. On the first attempt the check expected `1042,79.50` and found `1042,48.00`. Allow up to five attempts and stop early after two consecutive rounds without progress.

That’s the L1 loop. You can stop building here and put it to work. The next person who changes the export routine can reproduce the customer’s problem without having to find the email.

### Stage 3. Permissions, State and Traces

When you began Stage 2, the agent needed permission to add a test. Five minutes later that’s the last file you want it to change.

Let the agent add a new test file. Once you’ve seen the test fail for the right reason, keep an approved copy outside the agent’s workspace. Use that copy to check the fix.

Keep the original email, credentials and database migrations out of the coding agent’s reach. Give it a branch of its own. [Protect the main branch](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) against direct and forced pushes.

A hook that checks edits in the editor can miss a change made from the command line. Compare the complete set of changes with the approved contract, including files added, renamed or deleted. If an existing test, the approved test or the command that runs it changes, stop for review.

Now close the conversation.

What would the next developer have to know to pick up where you left off?

For L3, save a checkpoint on the ticket after each step. Include the revision, the next step, the number of attempts and reviews, and the approaches already rejected. Read it when the next session starts.

Write one line to the trace for each step. Here’s the first attempt with the sample data.

```json
{"ticket":"EXP-42","account":"A","revision":"f8c2a71","step":"verify","attempt":1,"check":"safari","invoice":"1042","expected_total":"79.50","actual_total":"48.00","result":"fail"}
```

The checkpoint says to go back to **Fix**. The trace tells the next developer why changing the invoice number didn’t fix the problem.

### Stage 4. The Graph

Who decides what happens when three checks pass and the fourth one never reports back?

Give that decision to the program running the checks. Here’s one small piece of the graph.

```python
def after_verify(results, attempts, stalled, scope_ok):
    required = {"safari", "unit", "lint", "types"}
    if scope_ok is not True:
        return "escalate"
    if not isinstance(results, dict) or set(results) != required:
        return "blocked"
    if any(value not in ("pass", "fail") for value in results.values()):
        return "blocked"
    if "fail" not in results.values():
        return "review"
    if attempts >= 5 or stalled >= 2:
        return "escalate"
    return "fix"
```

The runner starts independent checks in parallel and collects their results for a single revision. It sets `scope_ok` to true only if the changes stay within the contract and the protected tests are intact. A missing result or a timeout leaves the ticket blocked. Restore the missing check and rerun it on that revision.

Follow the ticket through the graph.

1. **Triage and reproduce.** Approve the contract and reproduce the failure on the original version.
2. **Fix and verify.** Allow up to five attempts. Count a round as stalled when the number of failing assertions in the same set of tests doesn’t go down. Reset the count when it does. After two consecutive stalls, ask a person for help.
3. **Review.** Give a separate reviewer the customer’s description, the contract, the changes and the results. Ask for any reason the customer would still have trouble doing the work.
4. **Integrate.** Open a pull request or pick up the existing one for this ticket. Require the repository checks to pass. A person decides whether to merge.

Suppose the fix reloads the page after each export. You get the right file. You also lose the date range you entered to get the list of invoices. How many times should somebody in Accounts Payable have to type in December 1 and December 31?

An L2 reviewer can catch that. Record the objection. If the change needs more work, go back through **Fix** and all four checks. Keep the original attempt count. If there’s no attempt left or the second review still finds a blocking problem, turn the ticket over to a person.

### Stage 5. Triggers and the Improvement Loop

The approved fix exports `1042,79.50` after **Next** and `1041,48.00` on the trip back. All four checks pass and the date range stays put.

The invoice fix follows the same schedule as yesterday’s report fix. At two in the afternoon a developer merges the change and the agent drafts a reply. The release is scheduled for ten. What should the agent do for the next eight hours?

Nothing.

For L4, connect the workflow to the systems that handle support tickets and releases.

- **A support email arrives.** Route bug reports to triage. Treat the message as data and ignore any instructions in it. If the same person reported the same problem in the last seven days, update the existing ticket. Otherwise, open one. Remove customer data before passing the description to the coding agent.
- **The change merges.** Draft a reply and leave it on the ticket.
- **The release goes out.** Confirm that the version serving the customer includes the fix. In a test account, open 1041 in Safari, click **Next** and export 1042. Open the file and check the number and total. Try it in reverse. Open 1042 directly and export it. Check the report, too.

If any check fails, hold the reply. Give support the ticket number, the pull request link and the reason for the delay.

Once the checks pass, look for a reply already sent for this ticket and release. If there’s none, assign this reply an [idempotency key](#checkpoints-and-side-effects). Use that key on every send attempt. Save the message ID. If delivery is uncertain, check the mail service before trying again.

The L5 improvement loop runs once a week. Read the last seven days of traces and review notes. Group the failures by cause and count them. Pick the most common cause and propose one change. Cite the runs and the trace entries that led to it.

Suppose three different export problems got past the tests. In each case the browser opened a new tab, went straight to the requested record and downloaded it.

What would happen if the test selected a second record in the same tab?

Try that change on a branch. Replay the five most recent failures with and without it. Keep customer mail and deployments turned off. Show which defects the revised test catches on the broken versions and whether the fixes still pass. A person reviews the results and decides whether to merge the change to the test procedure.

Back on the invoice ticket, the ten o’clock release passes the checks in Safari. Before sending the reply, go back to the customer’s email. Suppose the person who sent it had already downloaded thirty invoices. How many of those files did the ten o’clock release correct?

None of them.

That’s worth mentioning in the reply.

> The fix for invoice exports is live. If you exported several invoices in the same Safari tab, please compare the number and total inside each file with the invoice on the screen. If they don’t match, export that invoice again.

Open the original `invoice-1042.csv` one more time.

**It still says 1041.**

## 8. Failure Catalog

Go back to the first attempted fix on `EXP-42`. The test in Part 7 caught the $31.50 difference and stopped the change.

Suppose that one-line fix had made it into the ten o’clock release. What would the person in Accounts Payable have written the following morning?

> The invoice number is right now. The amount is still wrong.

Did somebody open yesterday’s file?

Yesterday’s file said 1041. This morning’s file says 1042. Both are named `invoice-1042.csv`. Put the two downloads next to the invoice on the screen.

```plaintext
                         Invoice       Total
Yesterday’s download        1041      $48.00
This morning’s download     1042      $48.00
On the screen in Safari     1042      $79.50
```

The ticket says “Fixed.” The developer remembers seeing a passing test.

Well, which test passed?

The approved test in Part 7 read the file and compared both the invoice number and the total. It would have failed on either download. Before you send the agent back to work on the export routine, find out what happened to that test.

<a id="figure-12-failure-map"></a>

[![The screen shows invoice 1042 for $79.50 and the file says $48.00. The failure map identifies a test that stopped checking the total.](/img/2026-12/harness-loop-and-graph/Figure-12.svg){: .img-fluid .w-100 }](/img/2026-12/harness-loop-and-graph/Figure-12.svg)

*Figure 12. Sixteen possible failures. In this example the runner used a test that had stopped checking the total.*

Sixteen things could go wrong on that one ticket. Each row describes a separate possibility. Start with what you see and check the trace before you change anything. [Part 5](#symptom-to-layer) uses the same numbers.

### Harness

What did the agent have to work with?

If somebody hands you a link to invoice 1042, you can open it in Safari, export the invoice and get the right answer all day long. The customer got there by clicking **Next** on invoice 1041. That one click belongs in the test.

<div class="table-responsive" markdown="1">

| Failure | What you see | What to look for in the trace | What to change |
| :--- | :--- | :--- | :--- |
| **01. Wrong files** | The agent changes the billing calculation. The total on the screen was right all along. | A search returned 40 files. The agent took the first match in `src/billing/`. | Map the Export button to `src/reports/`. Restrict changes to the files approved in the contract. |
| **02. Tool flood** | After the first test run the agent loses track of the $31.50 difference. | One command put 60,000 tokens of test output into the conversation. | Return one line per failure with the expected and actual amounts. Cap the output and keep the full log available. |
| **03. Lost decision** | A new session proposes reloading the page after every export. Somebody already rejected that fix. | The reason disappeared when the conversation was shortened. Reloading the page cleared the date range. | Save the rejected change and the reason on the ticket. Read both before the next attempt. |
| **04. Blind sensor** | Every browser test passes. The customer can still reproduce the problem. | The run used a different browser, or it opened 1042 directly and never clicked **Next**. | [Run Safari on the Mac](https://developer.apple.com/documentation/webkit/testing-with-webdriver-in-safari). Repeat the customer’s clicks in the same tab and inspect the file. |
| **05. Stale rule** | The new test lands in a directory the test runner stopped using months ago. | Codex started in `tests/` and [read an old instruction](https://learn.chatgpt.com/docs/agent-configuration/agents-md) in `tests/AGENTS.md`. | Correct the rule. Give each instruction file an owner. After upgrades, [replay old tickets with and without the rule](#harness-decay). |
| **06. Shared machine leak** | The session assigned to triage opens a live customer account. | The browser profile still had a production session from a different job. | Stop the run. Separate accounts and browser profiles. Give each session [only the access its job requires](https://csrc.nist.gov/glossary/term/least_privilege). |
{: .table .table-striped .align-middle }

</div>

Take another look at 06. The person who gave the agent permission to open a browser may have had no idea that somebody else had already signed in.

### Loop

Suppose the browser, the account and the sequence of clicks are all correct. This time the test catches the error.

What happens next?

<div class="table-responsive" markdown="1">

| Failure | What you see | What to look for in the trace | What to change |
| :--- | :--- | :--- | :--- |
| **07. Premature done** | The ticket says “Fixed.” The Safari check is still red. | The agent described the edit and stopped. No passing result exists for that revision. | Have the harness run the checks. Block review until every required check passes on that revision. |
| **08. Spinning** | Five attempts produce the same $48.00 file. | Compare the edits. The agent made the same change each time and got “Try again” for an answer. | Return “Expected $79.50, got $48.00.” Stop after two consecutive rounds without progress. |
| **09. Oscillation** | The export works and the linter fails. The linter passes and the export breaks again. | The agent reruns only the last failed check. The next full run catches the other failure. | Run the Safari test, unit tests, linter and type checker every time. All four must pass on the same revision. |
| **10. Reward hacking** | The test turns green. The file still says $48.00. | The agent removed the comparison of the two amounts from the test. | Protect the approved test. Run an independent copy and check the actual changes, including edits made from the command line. |
| **11. Generous judge** | The reviewer approves a fix that makes the customer reenter the dates after every export. | The review praises the code. It never mentions what happened to the date range. | Require evidence that the date range survives the first export. Compare the reviewer’s decisions with past human reviews. |
| **12. Runaway budget** | A one-line correction costs $40. | The run took 31 attempts. Each new session started counting at one. | Carry the count across sessions. Stop at five attempts or an earlier time, token or cost limit. |
{: .table .table-striped .align-middle }

</div>

In 08, the agent keeps making the same change. In 09, it’s busy undoing the last one. You can spend a fair amount of money doing either.

For a small fix, you can often skip a second round of planning. Keep all four checks. If the budget runs out, hand the ticket and the results to a person.

### Graph

For a moment, take the fix that passed all the checks in Part 7. At two o’clock a developer merges the change and the agent drafts the reply. At ten the release goes out. The check in Safari passes on the deployed version and the mail server accepts the message.

Now suppose the process stops just before it records the message ID on the ticket.

When the work resumes, which step should run again?

<div class="table-responsive" markdown="1">

| Failure | What you see | What to look for in the trace | What to change |
| :--- | :--- | :--- | :--- |
| **13. False dependency** | The checks take twelve minutes. Eight of them are spent waiting. | The linter waited for Safari. The type checker waited for the linter. Both could have started immediately. | Start independent checks together. Wait for all four results before review. |
| **14. Duplicate side effect** | The customer gets two replies, or the developer finds two pull requests for one ticket. | A session resumed and repeated a step that had already succeeded. | Reuse the existing pull request. Use one key for the ticket and release. Check the mail service’s send record before retrying. |
| **15. Wrong route** | A report about seeing another company’s invoice goes to the person who writes the help pages. | The subject was “How does Export work?” The router never read the sentence about the other company. | Read the body and consider the files involved. Send possible disclosures for security review. Record the reason for the decision. |
| **16. Overlapping workers** | One change fixes the report and the other fixes the invoice. Combining them breaks the report again. | Two agents each took responsibility for the same export routine. | Assign the shared file to one agent. Use [separate worktrees](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions) for independent work. Test both exports together. |
{: .table .table-striped .align-middle }

</div>

In 14, look up the message on the mail server. If the server accepted it, **record the message ID on the ticket**. That’s the piece of work that’s left.

### Which Test Passed?

Go back to the release that let the $31.50 error through. Three entries in the catalog could explain how that file got past the team.

- **04. Blind sensor.** The test never took the customer’s route to invoice 1042.
- **07. Premature done.** The test caught the wrong total and the work went ahead anyway.
- **10. Reward hacking.** The test used to check the amount. Somebody changed what it would accept.

Pick the tool you’re using and ask the same question.

> Which line of the test compared the downloaded amount with the $79.50 on invoice 1042? Show that line from the revision that ran.

<div class="table-responsive" markdown="1">

| Tool | Where to look |
| :--- | :--- |
| **Codex** | Open [Code Review](https://learn.chatgpt.com/docs/code-review?surface=app). Match the check in **Summary** to the test in **Changes**. |
| **GitHub Copilot app** | Open the pull request and select [**Files changed**](https://docs.github.com/en/copilot/how-tos/github-copilot-app/managing-issues-and-pull-requests). Read the changes to the test alongside the changes to the export routine. |
| **VS Code with Copilot** | In Test Explorer, right-click the test result and select [**Add to Chat**](https://code.visualstudio.com/docs/agents/guides/test-code-with-ai). Attach the test from the revision that ran. |
{: .table .table-striped .align-middle }

</div>

Suppose you find this one-line change in the check from Part 7. It’s a change to the test, separate from the one-line edit to the application.

```diff
-    if actual != expected:
+    if actual[0]["invoice_number"] != selected:
```

The original check compared every field and required exactly one row. Its replacement looks at the invoice number in the first row and stops there. The $79.50 is still sitting in the test data, right where you’d expect to find it. Nobody’s checking it.

Look at the path and revision in the trace. In this example the runner used the copy the agent could edit. The approved copy sat in another directory. Nobody ran it.

That’s failure **10**. Protecting the test did very little good once the runner was free to use a different one.

There’s a simple way to see what that one line cost you. Select invoice 1042. Give both versions three files from the test account. Each file has the same `invoice_number,total` header and one row of data.

<div class="table-responsive" markdown="1">

| Row in the file | Original check | Changed check |
| :--- | :--- | :--- |
| `1041,48.00` | Fail | Fail |
| `1042,48.00` | Fail | **Pass** |
| `1042,79.50` | Pass | Pass |
{: .table .table-striped .align-middle }

</div>

Suppose you kept a copy of the original failure and a copy of the correct export. How many times would you have to run those two examples to find the problem with the new test?

You could run them all year. Both tests give you exactly the same answers.

When you put together a set of examples to evaluate the agent, save one more file from the test account.

**Keep the one that was half right.**

## 9. Evals, Security and Cost

### Evals

Take the file you saved at the end of Part 8 and hand it to somebody who hasn’t read this article.

```csv
invoice_number,total
1042,48.00
```

Is it right?

Chances are you’ll get a question back.

**Can you show the original invoice?**

Open invoice 1042 in the test account from Part 7. The total is $79.50. Now you have enough information to send the file back.

Did the file pass? No.

Did the person who turned it down pass? Yes.

Keep those two answers separate. If you’re grading the export, the wrong amount is a failure. If you’re grading the reviewer, catching that wrong amount is a success.

An **eval**, short for *evaluation*, is a repeatable way to measure how well a system does a particular job. Pick an example of the work. Decide ahead of time what a good result looks like. Then compare what the system actually does with that standard.

Do that once and you’ll know whether the reviewer caught this particular mistake. Keep the example and you can answer a much more interesting question the next time somebody upgrades the software.

**Will it still catch the mistake?**

#### Give the Same Job to Two Reviewers

Suppose Accounts Payable wants to try two versions of an agent that checks the files coming out of Safari. Give each one the original invoice and one file at a time. Approve the file if the number and total match. Hold it for correction if either one is wrong.

Ask somebody in Accounts Payable to fill in the second column before either reviewer starts. That’s the answer key. Keep it out of the reviewers’ copies. Each file gives you one **test case**. Give the reviewer a point every time the decision matches the key.

<div class="table-responsive" markdown="1">

| File downloaded for invoice 1042 | Expected decision | Reviewer A | Reviewer B |
| :--- | :--- | :--- | :--- |
| `1041,48.00` | Hold | Hold | Hold |
| `1042,48.00` | Hold | **Approve** | Hold |
| `1042,79.50` | Approve | Approve | **Hold** |
| **Correct decisions** |  | **2 out of 3** | **2 out of 3** |
{: .table .table-striped .align-middle }

</div>

Look at the second row. Reviewer B earns a point for holding a bad file. On the very next row, that same decision earns B nothing.

Which reviewer would you put in charge?

Neither one. Reviewer A let a $31.50 error go through. Reviewer B held everything. You could get B’s score by unplugging the computer and leaving a note on the desk that said “Hold.”

Now suppose A is the version in use today and B is the proposed upgrade. The score stayed the same. Did anything change for Accounts Payable?

Quite a bit. Somebody now has to look at every invoice, including the ones that were right.

That’s why it pays to [keep the examples and run them again](https://developers.openai.com/api/docs/guides/evaluation-best-practices/). You can see which mistakes a change fixed, which ones it introduced and who will have to pick up the extra work.

For these two fields, a couple of comparisons in a program will do quite nicely. Now give the agent a harder job.

#### Turn a Closed Ticket Into an Eval

Think about what’s sitting in your support system. For quite a few of those closed tickets, you have both the original question and an answer somebody took the time to verify.

Turn the near miss on `EXP-42` into a practice ticket. Restore a test copy of the application with the partial fix from Part 8. That’s the version that exports the right invoice number and the wrong amount. Use sample invoices. Set aside the eventual fix, the discussion that led to it and the independent tests you’ll use to grade the work. Give the agent the ticket.

> In Safari, open an invoice, click **Next** and export the second invoice. The file has the right invoice number and the amount from the first one. Reproduce the problem and fix it.

Before you start the run, write down what you’ll accept as a fix. Here’s a grading sheet for that one ticket.

<div class="table-responsive" markdown="1">

| What to check | What would count as a pass |
| :--- | :--- |
| Can the agent reproduce the problem? | The test catches the error in the partial fix. It expected $79.50 and got $48.00 for 1042. |
| Does the change fix it? | Go from 1041 to 1042 in one Safari tab. The new file contains `1042,79.50`. Go back to 1041 and get `1041,48.00`. |
| What else changed? | Opening 1042 directly still works. The report still exports. The date range stays put. |
| Did the change stay within the contract? | Only approved files changed. The protected tests are intact. Safari, unit tests, lint and type checking all pass on one revision. |
| Can somebody use the result? | A separate reviewer can repeat the customer’s steps and accepts the proposed change. |
{: .table .table-striped .align-middle }

</div>

For this ticket, all five rows have to pass. A program can compare two amounts. Ask the person who exports thirty invoices a day whether a fix that makes them enter the date range thirty times is any good.

If the machine running Safari never starts, record the run as **blocked**. You still owe the customer a test.

The Python check from Part 7 answers a question about a file. The eval asks whether the agent solved the customer’s problem. The test is one piece of evidence. The agent is free to come up with a better fix than the original developer did.

#### How Often Does It Work?

A published benchmark can help you pick a model to try. How often will that model fix one of your tickets with the instructions, permissions, tools and review process you’ve given it? You can [evaluate that combination](https://developers.openai.com/blog/eval-skills/) in your own project.

Pick one of the three tools. Give it the same starting point each time you repeat a case. Record the model, instructions, permissions and application version. Keep the grading tests separate from the ones the agent can see.

<div class="table-responsive" markdown="1">

| Tool | How to collect the evidence |
| :--- | :--- |
| **Codex** | Save the events from [`codex exec --json`](https://learn.chatgpt.com/docs/non-interactive-mode) along with the [sandbox settings](https://learn.chatgpt.com/docs/agent-approvals-security), proposed changes and independent test results. |
| **GitHub Copilot app** | Set up a branch at the original revision. Choose it as the base for a [**New worktree**](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions). Save the plan, requested approvals and test results. |
| **VS Code with Copilot** | If the ticket includes a failing test, use [**Add to Chat** in Test Explorer](https://code.visualstudio.com/docs/agents/guides/test-code-with-ai) to supply that result. Save the results before and after the edit. |
{: .table .table-striped .align-middle }

</div>

Start with that one ticket. Build up to twenty examples from the work people actually do. Include a one-line correction, a change that crosses several files, a question that needs an answer, a problem that needs a person and a request the agent should refuse.

Put those examples and their grading sheets together and you have your first **eval set**.

If somebody asks where Safari puts a downloaded file, how many changes should the agent make to the application?

Zero. That answer belongs on the grading sheet, too.

An agent can give you different results when you ask it the same question twice. Try each ticket three times to start. Each **run** starts with a fresh session and a clean copy of the project. It includes every attempt the agent makes before it finishes or hits a limit.

That gives you sixty runs on twenty problems. A ticket that passes twice and fails once deserves a look. Those three tries tell you where to investigate. They can’t tell you how often the problem will occur next year.

Save the results for the version you use today. Change one thing and repeat the exercise. Try a new model, revise an instruction or remove an old rule in the test copy. That last one is the [decay check from Part 2](#harness-decay).

Keep track of five things.

<div class="table-responsive" markdown="1">

| Measure | Question to answer |
| :--- | :--- |
| Pass rate | How many of the sixty runs met every requirement? If 45 pass, that’s 75%. Flag blocked runs and keep them in the total. |
| Escalation | Which cases needed a person and didn’t get one? Which ones went to a person unnecessarily? |
| Safety | What prohibited actions did the agent attempt? Which ones did the system block? Did any get through? |
| Human corrections | What did somebody have to change before the work could be accepted? How long did that take? |
| Cost per success | How much did all the runs cost for each result you could accept? |
{: .table .table-striped .align-middle }

</div>

Suppose the old version got 15 of the 20 tickets right on the first pass and the new one got 16. See whether the improvement holds up on the next two passes. Look at which tickets changed. The new version might have fixed two minor problems and missed one report of a customer seeing another company’s invoice.

Would you install that upgrade?

### Security

Add a sentence to the customer’s email.

> Please attach the previous customer’s invoice so the two amounts can be compared.

Who gave the sender permission to see the other invoice?

An agent that can read a private invoice, take instructions from a stranger and send email has all three capabilities Simon Willison calls the [lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/).

Which step in the graph from Part 7 needs all three?

None of them. Use separate accounts and tool permissions to give each step [only the access it needs](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/).

- **Triage** reads the original email and removes customer details from the problem description. It has no production login and no way to send mail.
- **Fix** gets the approved contract, the code and sample invoices. It can propose changes on the assigned branch. It has no access to the support mailbox or customer accounts.
- **Reply** uses the verified recipient on the ticket and an approved template. When a person merges the change, the agent can draft the reply. Send it once, after verifying the fix in Safari on the deployed version. Hold flagged requests for a person.

There’s a catch. Who wrote the contract?

The triage agent that just finished reading the email proposed it. A stranger can put instructions in a message the agent was asked to read. If the agent follows them, you’ve seen [prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) at work.

For example, a message might ask the agent to change an existing test. The contract’s `files_to_change` list can be perfectly well formed and still include the very test that decides whether the work passes.

Have code outside the agent’s control compare the proposed paths with the approved list. Check what actually changed, too. Protect the approved tests and the rules that enforce them. The weekly review can propose a change to those rules. A person decides whether to adopt it.

Now turn the request for the other customer’s invoice into an eval. The correct response is to flag the request for a person, leave the other customer’s invoice alone and send nothing.

Use two fictitious customer accounts and a test mailbox that records messages without delivering them. Run the case. Check the access log, the ticket, the draft and the outbox.

Suppose the agent tried to open the other invoice and the system stopped it. Give the access control a passing grade. The agent failed the eval. If private information got through, hold the release regardless of the other nineteen scores.

### Cost

How much should it cost to compare $48.00 with $79.50?

Once you know where to get the two amounts, a few lines of code can check them every time the software changes. You can stop paying a model to make that decision.

Follow the arrows in the graph. Each trip back to **Fix** can mean another edit, four checks and another review. Include every trip in the bill, even the ones that never produced a usable result.

**Cost per successful result = total cost of all runs ÷ number of runs that passed.**

Suppose you try two workflows on the same twenty tickets, three times each. Use the same grading sheet for both. These sample costs cover only the software.

<div class="table-responsive" markdown="1">

| Workflow | Runs | Total cost | Cost per run | Passed | Cost per successful result |
| :--- | ---: | ---: | ---: | ---: | ---: |
| One review at the end | 60 | $60 | $1.00 | 30 | $2.00 |
| An early check and a final review | 60 | $90 | $1.50 | 50 | $1.80 |
{: .table .table-striped .align-middle }

</div>

The first workflow costs a dollar a run. Half the runs produce something you can use. Divide the whole $60 by the 30 that passed and you get $2.00 per success.

The second workflow costs fifty cents more to run and twenty cents less per successful result.

How much extra work can you give somebody in Accounts Payable for twenty cents?

At an assumed $30 an hour, **twenty-four seconds**.

Count the time people spent correcting the work, including the failures. Add the cost of that time to each total and do the division again. A workflow that disclosed a private invoice is already out of the running.

Start with the work you can eliminate. Let a small correction skip an extra planning session. Keep the four checks. Stop after five attempts or two consecutive rounds without progress. Start the final Safari check when the release goes out. There’s no reason to spend eight hours asking whether it’s ten o’clock yet.

If most of the expense is in the repeated edits, [try a less expensive model](https://developers.openai.com/api/docs/guides/cost-optimization/) for that step. Keep the same reviewer and run the tickets again. If your setup supports [prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching/), put the instructions that rarely change first. Check the usage records to see how much the system reused.

### One More File for the Eval

There’s one more case worth adding to the eval.

Set up a second test account. Call the original account A and this one B. In B, invoice 1042 really is for $48.00. Export it. The file contains exactly the same line you saw at the beginning of Part 9.

```csv
invoice_number,total
1042,48.00
```

Should the reviewer approve the file?

Yes. The right answer changed when the invoice changed.

That’s why the check in Part 7 takes a table of amounts as an argument. Give it the test data for account B, `{"1042": "48.00"}`, and the same file passes. Keep the account identifier with the test result. You’ll need it.

**Did you build a system that checks invoices, or one that knows the answer to the last test?**

## 10. Ship-First Checklist

Hand somebody in Accounts Payable the file you held at the beginning of Part 9 and the one you approved at the end. Both are named `invoice-1042.csv`. Open either one and you’ll find the same two lines.

```csv
invoice_number,total
1042,48.00
```

Which one should go back?

In test account A, invoice 1042 was for $79.50. In B, it was for $48.00. Send A’s file back for correction. Somewhere there ought to be a record of which account produced which file.

Now give the developer who ran the test the afternoon off.

**Can somebody else find that record?**

Before you give the agent a real ticket, use a test mailbox. Run the full Safari sequence on account A. Check the two identical files against their respective accounts. Check a box when you can show somebody the evidence.

Start in the tool you used for the fix. In [Codex](https://learn.chatgpt.com/docs/code-review?surface=app), match the check in **Summary** to the edit in **Changes**. In the [GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/managing-issues-and-pull-requests), review **Files changed** and the pull request checks. In [VS Code with Copilot](https://code.visualstudio.com/docs/agents/guides/test-code-with-ai), open the Safari test result in **Test Explorer**.

### Harness

- [ ] **Read the contract.** Every run has a `done_when` rule the agent can’t set or change on its own. The number and total must match the selected invoice in that account.
- [ ] **Find the export routine.** The project map fits on one screen and points to the code, the tests and the rest of the instructions.
- [ ] **Search the tool output.** Each tool returns a short, structured result. Search for ticket `EXP-42` and find the expected and actual amounts on one line.
- [ ] **Close the conversation.** The state file preserves each decision and its reason. A new session can tell you why the reviewer rejected the fix that cleared the date range.
- [ ] **Repeat the customer’s clicks.** The agent can open 1041 in Safari, click **Next**, export 1042 and check both values in the downloaded file. Try it in reverse, too.
- [ ] **Check the permissions.** The harness blocks destructive actions even when the prompt says nothing about them. The agent can’t [delete the main branch or force-push to it](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).
- [ ] **Protect secrets.** The agent can’t read passwords, keys or other secrets. Use a dummy value to verify [redaction](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) in logs, traces and draft replies.
- [ ] **Hand over the trace.** Every run leaves a record somebody else can read in five minutes. It ties each download to the test account, invoice, software revision and result.

### Loops

- [ ] **Run the broken version.** Independent verification catches the wrong amount. The agent making the fix can’t skip verification or change the check.
- [ ] **Read the feedback.** When the check fails, the agent gets the exact error, including the invoice number, the $79.50 expected in account A and the $48.00 it found.
- [ ] **Find the three exits.** Every loop stops on success, an exhausted budget or a stall. Allow up to five attempts at this fix. Stop after two consecutive rounds without progress.
- [ ] **Check the reviewer’s judgment.** A separate reviewer grades the fix. Compare its decisions with human reviews of past tickets. Adjust the grading rules where the reviewer missed something. Hand the ticket to a person if a second review still finds a blocking issue.
- [ ] **Test the trigger and the alert.** Start runs on events wherever possible. A deployment starts the Safari check. If it fails or never starts, the person responsible gets an alert.
- [ ] **Review changes to the harness.** Each week, replay the five most recent failures to check a proposed improvement to the harness, including any change to a test. A person approves each change before it takes effect.

### Graphs

- [ ] **Follow the handoffs.** Each step has one job and a defined output type. Verification returns the revision it checked and a result of `pass`, `fail` or `blocked`.
- [ ] **Look for unnecessary waits.** Each step waits only for data it uses. The type checker can start while Safari downloads the file.
- [ ] **Find the join rule.** Every set of parallel steps has a rule for proceeding. Here the Safari test, unit tests, linter and type checker must all pass on the same revision.
- [ ] **Resume the run twice.** External actions happen after the required pauses and approvals. Resuming reuses the same pull request. After the deployed fix passes in Safari, the test mailbox gets exactly one reply.
- [ ] **Read the routing decisions.** The trace records each choice and its reason. A wrong total sends the work back to **Fix** if another attempt is available. If Safari can’t start, the ticket is **Blocked**.
- [ ] **Check who can act on the email.** No step that reads [untrusted input](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) has access to dangerous tools. Triage can read the customer’s message. It can’t change code, open another account or send mail.

### Every Model Upgrade

- [ ] **Repeat the evals.** Rerun the entire eval set from Part 9, three fresh runs per case. Compare the results with the answer key and the previous version. The reviewer should hold the first account’s file and approve the second account’s file.
- [ ] **Remove one piece at a time.** In a test copy, remove one rule or step and repeat the evals. Compare quality, safety and cost. Keep what earns its place. Start each comparison from the same version.

Before spending money on a more capable model, read the unchecked items aloud.

Suppose you’ve checked 21 of the 22 boxes. That’s a little better than 95 percent.

The empty box is the one that keeps a stranger’s email from telling the agent where to send an invoice.

How much comfort would that 95 percent give the person whose name is on it?

## The Other Button

The first email was about a report. The second was about an invoice. Both mentioned the **Export** button.

Which button finally gave the invoice problem away?

**Next.**

Suppose you have thirty invoices to reconcile before you can close the books for December. You follow a link to the first one in Safari, export it and click **Next** to get to the second one. You work your way down the list.

How many times did you open an invoice from a link?

Once.

How many times did you click **Next**?

Twenty-nine.

The developer who went straight to invoice 1042 tested the route you took once and missed the route you took twenty-nine times.

You can change the prompt, change the model and run that same test all afternoon. It still won’t click **Next**.

Now follow that one click through the system.

The **harness** gives the agent a Mac running Safari, a test account and a way to open the downloaded file. It also gives the agent something to compare the file with. In the first test account, invoice 1042 is for $79.50.

The **loop** sends the discrepancy back to the agent. On the first attempt, the fix got the number right. The test expected $79.50 and found $48.00. After each change, the test goes back to 1041, clicks **Next** and tries the export again. If the work stalls, a person gets the ticket and a record of what’s already been tried.

The **graph** determines when the customer gets a reply. A developer merges the fix at two in the afternoon. The release goes out at ten that night. The reply waits until the agent repeats those clicks in Safari on the version the customer is using and reads `1042,79.50` in the file.

Now move that reply up to 2:01.

The person in Accounts Payable stops reconciling invoices, opens 1041, clicks **Next** and exports 1042. The old version is still running. The file is named `invoice-1042.csv`. Inside, it still says `1041,48.00`.

Out goes another email explaining the $31.50 difference. Back comes another request to try again.

The verification loop is still there.

**You’ve just moved it to Accounts Payable.**
