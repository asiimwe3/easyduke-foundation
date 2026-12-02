# EasyDuke Foundation

Website for EasyDuke Foundation, Fort Portal, Western Uganda: a community
development organisation running six programmes.

## Built from one file
`build.py` holds the layout, navigation, stylesheet and all page content, and
regenerates every page. Do not hand-edit the generated HTML; edit `build.py`
and run:

    python3 build.py        # all pages, styles.css, sitemap, robots, llms.txt
    python3 make_pdf.py     # proposal/EasyDuke-Foundation-Project-Proposal.pdf

## Pages
index, about, projects, six `project-*.html` pages, impact, partnerships,
donate, transparency, news, gallery, contact. `support.html` is a redirect to
donate.html so old links keep working.

## Updating the impact figures
Edit `data/impact.json`. A number is published; `null` shows "Awaiting
verification". Only enter figures checked against records.

## Content rules
- No stock photography. Every image is the foundation's own, converted to WebP.
- No invented statistics, registration numbers, reports or partners. Anything
  unconfirmed is labelled as pending, in the page and in the proposal PDF.
- Children are never named, and photographs of children are described by scene.
- Donations and commercial investment are described separately, and no
  financial return is promised on a donation.

## Still needed from the organisation
1. Registration details and governance composition.
2. Verified impact baseline (children, farmers, youth, households, activities, jobs).
3. Donation channel: bank or mobile money details, or a payment provider.
4. Written safeguarding and anti-fraud policies.
5. Formal title and consent for the founder's name.
6. Custom domain, then add a `CNAME` file with the domain.
