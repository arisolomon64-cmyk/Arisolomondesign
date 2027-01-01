# arisolomondesign.com

Repository for Ari Solomon's personal website ([arisolomondesign.com](https://arisolomondesign.com)): a speaker-first personal brand site for a designer, speaker, and Yeshiva Rabbi.

The site is **not built in this seed**. Claude Design finishes the design; Claude Code builds the production site here later.

## Workflow

1. **Claude Design** fixes and finishes the design using `handoff/PROMPT_CLAUDE_DESIGN.md` and the rest of `handoff/`.
2. Claude Design's export goes in **`design/`**.
3. **Claude Code** builds the site in this repo, following **`CLAUDE.md`** (design in `design/`, verified content in `handoff/content/`).
4. **Ari's assistant** adds new content by editing the content files and handles Netlify deploys.

## Content updates and full-resolution media

Content updates live in `handoff/updates/<n>/`. Read `CHANGES.md` first.

Full-resolution media lives in `/media-staging/`, mirroring the site paths. When building, copy or move those files to the matching public paths, replacing the small previews under the same filenames.

## Folder map

```
.
├── CLAUDE.md                 Build rules for Claude Code
├── README.md                 This file
├── .gitignore
├── design/                   Claude Design export (placeholder until step 2)
│   └── README.md
├── media-staging/            Full-resolution media, mirroring site paths
│   ├── images/
│   ├── logo/
│   ├── redesign/
│   └── videos/
└── handoff/                  Design and content handoff package
    ├── README.md             Package overview and the two-step process
    ├── PROMPT_CLAUDE_DESIGN.md
    ├── PROMPT_CLAUDE_CODE.md
    ├── ISSUES.md             Numbered problems in the current build
    ├── content/              Verified, publication-safe site content
    ├── updates/              Later content drops
    │   └── 19/               Package 19 content update (read CHANGES.md first)
    ├── images/               Web-preview images (full-res swapped in at deploy)
    ├── video/                Alt-Cast quote clip and posters
    └── screenshots/          Ari's phone shots, current build, original design
```

Content files are the source of truth for copy, facts, galleries, press, and partners. Do not invent names, numbers, quotes, or credits. Never commit credentials.
