import os
import datetime

def log_to_file(filepath, content):
    dirname = os.path.dirname(filepath)
    if dirname:
        os.makedirs(dirname, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

def subagent_trend_scraper():
    print("[Agent 1] Analisi dei problemi e della domanda in corso...")
    return "Multi-Tool Hub per Creator e E-commerce"

def subagent_product_architect(niche_name):
    """Return the reviewed app as-is; never rebuild HTML from untrusted input."""
    print(f"[Agent 2] Preserving reviewed CreatorHub app for: {niche_name}")
    with open("public/index.html", "r", encoding="utf-8") as source:
        return source.read()


def main():
    print("=== CREATORHUB FACTORY ===")
    niche = subagent_trend_scraper()

    # Keep the reviewed public app intact by default. Regeneration is an explicit opt-in.
    if os.environ.get("FORCE_REGENERATE") == "1":
        saas_html = subagent_product_architect(niche)
        log_to_file("public/index.html", saas_html)
        app_status = "Legacy app template regenerated (review before publishing)."
    else:
        app_status = "Reviewed public/index.html preserved; no generated overwrite."

    report = (
        "# CreatorHub Factory Execution Log\n"
        f"- Date: {datetime.datetime.now().isoformat(timespec='seconds')}\n"
        f"- Focus: {niche}\n"
        f"- Status: {app_status}\n"
        "- Note: this script does not research live demand, publish to hosting, or collect payments.\n"
    )
    log_to_file("agent_log.md", report)
    print(app_status)


if __name__ == "__main__":
    main()
