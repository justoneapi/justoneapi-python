const dispatchUrl =
  "https://api.github.com/repos/justoneapi/justoneapi-python/actions/workflows/ci.yml/dispatches";

export default {
  async scheduled(controller, env) {
    controller.noRetry();
    const scheduledHour = new Date(controller.scheduledTime).toISOString().slice(0, 13) + "Z";
    const token = env.GITHUB_ACTIONS_TOKEN;
    if (!token) {
      throw new Error("GITHUB_ACTIONS_TOKEN is required to dispatch the SDK CI.");
    }

    const response = await fetch(dispatchUrl, {
      method: "POST",
      redirect: "manual",
      signal: AbortSignal.timeout(15_000),
      headers: {
        Accept: "application/vnd.github+json",
        Authorization: `Bearer ${token}`,
        "Content-Type": "application/json",
        "User-Agent": "justoneapi-python-hourly-ci",
        "X-GitHub-Api-Version": "2026-03-10",
      },
      body: JSON.stringify({ ref: "main", inputs: { scheduled_hour: scheduledHour } }),
    });

    if (!response.ok) {
      await response.body?.cancel();
      throw new Error(`GitHub dispatch failed with HTTP ${response.status} for ${scheduledHour}.`);
    }

    const result = await response.json();
    if (!Number.isSafeInteger(result.workflow_run_id) || result.workflow_run_id < 1) {
      throw new Error(`GitHub did not return a workflow run ID for ${scheduledHour}.`);
    }

    console.log({
      event: "sdk_ci_dispatched",
      scheduled_hour: scheduledHour,
      workflow_run_id: result.workflow_run_id,
    });
  },
};
