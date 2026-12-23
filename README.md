# Aspects of Sri Krishna 2026

One-day event page. Friday 25 December 2026, Sri Vishnu Mohan Foundation, 7/15 New Giri Road, T. Nagar, Chennai.
Same layout, components and tracking as the Chidagni 2026 page. Plain HTML, CSS and JavaScript, no build step.

- Intended public link: https://live.svmf.in/krishna-conference (a Switchy link that must point at the hosted page)
- Hosted page: https://shyamsundar-stack.github.io/aspects-of-sri-krishna-2026/ (once published)
- Preview: `python -m http.server 4321` in this folder

## Before sharing

1. Done: the Switchy link is live.
2. Done: the YouTube stream is scheduled on SVMF for 9:15 am and set in `STREAMS` (https://www.youtube.com/watch?v=AsANmPixmA8).
   Auto-start and auto-stop are off. The technician must attach a stream key (or Restream) to this stream and press Go live;
   a new broadcast would have a different link. After a schedule change run `python _source/make_youtube.py`
   and paste the new text into YouTube.
3. Points to confirm with the organisers:
   - The speaker sheet (used here) has Shri. M. K. Sudarshan at 4:00 pm and the valedictory at 4:45 pm.
     The printed schedule omits him and has the valedictory at 4:15 pm. The printed schedule page is not on the site.
   - Dr. Radha Raghunathan follows the updated sheet; print says Raghunandan.
   - Ms. Swapna Nair follows print and the participant list; the sheet's schedule says Dr.
   - "Samapurnananda Sanskrit University" is as printed; the usual spelling is Sampurnanand.
   - "many versus" in the printed note is corrected to "many verses".

## Changing the schedule

Names and times live only in `index.html`. Edit `data-start`, `data-end` and the visible time, then run:

```
python _source/make_calendar.py
python _source/make_cards.py
```

If an already shared image changes, raise `?v=` on the image URLs in the `<head>`.

## Tracking

Google Tag Manager `GTM-5XK8XFPK` (page views to GA4 `G-FTZY5GBWTR`, plus the Meta Pixel), shared with the
Chidagni and Krishna Utsavam pages. GA4 tells the sites apart by page path, `/aspects-of-sri-krishna-2026/`.

Events: `live_state`, `cta_click`, `nav_menu_open`, `outbound_click` (zoom, youtube, maps, phone, website),
`calendar_add`, `share_open`, `share_method`, `share_complete`, `stream_mount`, `stream_play`, `section_view`,
`scroll_depth`, `tracked_link_open`. Parameters are as in the Chidagni README.

The container has no event tags, so on 23 December 2026 only page views reached GA4 from the older pages.
This page sends its events to GA4 itself (`DIRECT_GA4` in `main.js`). **If GA4 event tags are ever added to the
container, set `DIRECT_GA4` to false**, or events count twice. To see parameters in GA4 reports, register them
under Admin, Custom definitions.

Links handed out carry `?go=<source>.<item>.<target>`, turned into UTM tags with `utm_campaign=krishnaconference2026`.
