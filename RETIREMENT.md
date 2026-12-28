# NoCloudGPT website retired · December 28, 2026

Cloudflare permanently redirects the five former pages on the apex and www hosts. The DNS zone and GitHub Pages custom domain remain bound so the site can serve crawl instructions and return 404 for unmatched requests. The historical HTML, assets, old sitemap and build tools are excluded from the web output. They remain in Git for recovery and offline tests. Keep any future source-only files in the exclusion list.

| Old path | Target |
| --- | --- |
| / | https://colorschat.com/ |
| /software.html | https://colorschat.com/software |
| /services.html | https://colorschat.com/services |
| /contact.html | https://colorschat.com/contact |
| /pricing.html | https://terminal.glass/pricing/ |
| /sitemap.xml | https://colorschat.com/sitemap.xml |

The pre-existing model rule remains first. All rules preserve query strings and match only GET and HEAD on the apex and www. The non-HTML aliases for each of the five former pages also redirect. The pricing destination carries the original commercial licensing terms. The shop, fulfillment, support and mail services operate separately. Leave their records and the fulfillment Worker intact.

The archived revision is 68dbdcb41f610e743c905eb78256216a1f574f6d on archive/pre-retirement-20261228. Restoring the previous HTML deployment alone will leave Cloudflare redirects in place. Verify the intended origin and request explicit approval before reversing the web redirects. Do not remove the model rule.
