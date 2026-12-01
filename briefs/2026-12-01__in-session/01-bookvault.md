# Bookvault: copies sent by API, and a fulfilment member

The editor, in the conductor's session, 1 December 2026, with an attached debrief on print-on-demand shipping (Bookvault focus; the debrief is his material, kept with him): "Hi, here is the Amazon link https://amzn.eu/d/05J3o0kr. Now, can you look at this attached brief, which basically I would like to implement something like this because I already have some customers and people who want to send the book, but Amazon is not a good place to do it. So this seems like a great solution because I can just push it ... or one of the accounts here that we can create, maybe a sales or a distributor or even a drop shipping account that we can have here, or a fulfillment account that we can sort of agent we can set up here. Then you can have API access to this service, and then you can use it to send it. To send books. What do you reckon? Across the UK and Portugal, if not Europe."

Then: "yes, start on the Bookvault files and draft the role", with Bookvault's quote (189 x 246 custom, perfect bound, gloss, 70gsm cream, 133 colour pages: £5.22 a copy in the UK for 1 to 99 copies, $11.78 in the US), and "i will create the account now ... done".

The conductor's reading:
- Two routes: buyers through a shop connected to Bookvault (no agent sees an address); the editor's own sends through a fulfilment member with API access, one order per yes.
- The interior goes as it is: Bookvault's help ("What is bleed", read 1 December 2026) asks for bleed only where artwork reaches the trimmed edge, and nothing in the interior does. The cover is redrawn for Bookvault's spine width and 3 mm bleed, once his chosen paper gives the width.
- The fulfilment member is a draft (team/conductor/staffing/fulfilment/), for security's review and his agreement; nothing staffed, no key, no order yet.

## The first copy, 1 December 2026

The editor: "yeah, let's try to send a printed copy to my uk address", then (chosen in the session) his account's billing address, Delivery Group Tracked Economy, and a draft order he confirms and pays in the portal. The API key was saved at his word on the "Full Access" environment (a network secret for api.bookvault.app; nobody in a session sees it), after the conductor pointed out that every session there can use it.

Placed through the API as a transient order (no title set-up fee; SKU 080UWMPB246H189W: White 80gsm Bond, matte, perfect bound, 246 x 189 mm; 134 colour pages; files from rc2/upload/bookvault/), validated first, then placed with payMethod=Draft: Bookvault order 3126970, reference OHNA-UK-TEST-001, country GB, 1 copy, production £5.25 + delivery £4.57 = £9.82, status Draft. No address is recorded here.

## The library title, 1 December 2026

The editor: "Yes, all good. Can you continue?". The conductor created the title in his Bookvault library through the API, with no ISBN (Bookvault's placeholder 9679082000027; the KDP ISBN belongs to KDP): 134 colour pages, White 80gsm Bond, Cover Board, matte, perfect bound, 246 x 189 mm, spine 7.37 mm, £5.25 a copy printed in the UK. Both files given by URL with their MD5s (drops 2861068, cover, and 2861070, text; no errors). Status "Awaiting Payment": Bookvault proofs the files only after the £19.95 set-up fee, which waits for his yes.

## Approved, and the order moved onto the title, 1 December 2026

The cover was flattened (Bookvault's checker read Chromium's Type 3 fonts as unembedded); the editor uploaded both files in the portal, they passed, and he approved the proof: title 9679082000027 Active. The one-off draft 3126970 (never charged) was cancelled, and the same copy placed as a draft against the title: order 3127454, reference OHNA-UK-TEST-002, GB, 1 copy, Tracked Economy, for him to confirm and pay in the portal. No address recorded.

The editor asked for faster production ("can you change this order ... to have that priority production"). Priced as drafts: Express £14.68, Priority £18.23 (production £5.25 and delivery £4.57 the same; the difference is Bookvault's charge for the level). Kept: order 3127474, OHNA-UK-TEST-Priority, Priority production (about 3 working days), Tracked Economy, £18.23, draft for him to pay; 3127454 (standard) and 3127476 (express) deleted.

Paid by the editor in the portal, with delivery changed to DPD Tracked: order 3127474 Active, Priority production, DPD Tracked (Mon to Fri), £21.74.
