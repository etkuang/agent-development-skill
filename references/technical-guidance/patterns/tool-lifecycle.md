# How long should a tool keep a resource open?

Use this when the project manages a client, session, process or job. Skip it when the integration manages the whole lifecycle internally.

> “Load the CSV in Python, then plot a chart in the same session.”

The chart needs the first call's working data. Check the implementation for who starts the session, which calls share it and how it ends. For concurrent tasks, check whether their data can overlap. For cancellable work, check whether stopping the caller also stops the job.

Suppose the application already creates one worker per chart task and stops it on cancellation. If the task boundary leaves the normal end unclear, ask, “After the chart is ready, should the session close or stay open for follow-up questions about the same data?”

If the developer chooses to close it, record the following in **Implementation and effects** for the custom function `load_csv` in [tools and services](../../plans/tools-and-services.md).

> Start a Python worker for this task. Share it with `plot_chart` in the same task. The application stops the worker after saving the chart or when the task is cancelled.

Refer to that entry from `plot_chart` and the workflow. If follow-ups are required, agree on the later event that ends the session.

**Check** — Load two different files in concurrent tasks. Cancel one while the other plots. Verify that the first worker exits and the second plots its own data, then exits. For a local Python child process, [Python 3.14 `Popen.poll()`](https://docs.python.org/3.14/library/subprocess.html#subprocess.Popen.poll) reports an exit code once the process has ended. Checked 2026-12-14.
