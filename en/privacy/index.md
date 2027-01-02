Canonical: https://9xadn.com/en/privacy/
Updated: 2027-01-01

# Privacy notice · 9xADN

I’m Albert Garcia Pujadas, the data controller. You can reach me at [hola@9xadn.com](mailto:hola@9xadn.com).

**The 9xADN app.** 9xADN v0.06.11 is a local app for Windows, macOS and Linux. It needs no account, and your digital organisms (.9x), their memory and their rules stay on your computer. Starting in v0.04.1, the desktop app sends anonymous usage metrics on by default (1-click opt-out) to Umami Cloud (app.9xadn.com): 10 closed events (app_first_run, app_day, organism_created, mcp_connect_started, mcp_connected, mcp_connect_failed, first_approval, exploration_run, replication_done and error). Every event carries the app version, operating system, architecture, channel and language; some events add a value from a closed list, such as the template used, the assistant, the sensor, the result or a closed error code. No free text is ever sent — zero personal data (never organism names, file paths, rules, notes or memory content, and no installation identifier). They are on by default; you can turn them off with the 1-click toggle at the top of Settings, or by setting DO_NOT_TRACK=1 or XEN_TELEMETRIA=0. Apart from these metrics, the app sends no usage data to me or to any 9xADN server. If you sync between your own devices, the data travels through a folder you already sync; I don’t receive it. Each paired computer encrypts what it shares end-to-end for your other paired computers and signs it (Ed25519). Only signed data from paired computers is accepted. The sync service only sees encrypted files. Data only, never executables. If your sync service keeps a version history (Dropbox, iCloud, OneDrive…), older unencrypted copies made before v0.06.11 may still be in that history, and the app can’t delete them. Anything you send to a remote AI assistant (such as Claude Desktop or Grok Build) still goes to that provider under their terms.

**What happens when you visit 9xadn.com?** GitHub Pages hosts this site and logs visitors’ IP addresses for security purposes, under [GitHub’s privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement). This site sets no cookies. It uses Umami Cloud, a cookieless analytics service, to count aggregated page views, referrers and clicks on the download buttons. Umami sets no cookies, collects no personal data and does not track you across other websites. The 9xADN desktop app is separate; from v0.04.1 it can send the anonymous usage metrics described above, on by default (1-click opt-out).

**Downloads.** The download buttons link to files published on GitHub. When you download one, GitHub receives your request and sees your IP address.

**If you write to me.** If you email hola@9xadn.com, I use your address and your message only to read it and reply to you. OVH hosts the mailbox where I receive it. I keep the message only as long as needed to answer you and follow up on what you asked, and I don’t use it for newsletters or marketing.

**If you post a comment on GitHub.** Issues in qtorb/9xadn-web are public: anyone can see your GitHub username and the content and attachments you publish. GitHub processes this data under its privacy policy. You also choose and send any prefilled email from your own email app. I never send feedback content to Umami.

You can contact me at that address to request access, correction, erasure, restriction or portability of your data, or to object to processing where applicable. You may lodge a complaint with the [Spanish Data Protection Agency](https://www.aepd.es/).

2027-01-01

---
Download 9xADN v0.06.11: https://9xadn.com/en/download/ · hola@9xadn.com
