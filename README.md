# riftseal.com

Static website of RiftSeal. The pages at the repository root are generated: edit `tools/texts.py`, run `python3 tools/build.py`, and commit the regenerated pages together with the source. `tools/guard.py` checks links, banned words, the public receipt id and the pin digest, and that the committed pages match the generator output.

Deployed as Cloudflare Workers static assets with `npx wrangler deploy`.

