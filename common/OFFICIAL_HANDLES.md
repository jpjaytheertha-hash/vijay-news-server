# Official X handles for the daily news crawl (shared by VNN English, VNN Kannada, Research Desk, video sourcing)

Vijay, 29 Dec 2026 22:40: "For the daily news crawl use this handle as well [@DRDO_India – e.g. Pinaka LRGR test video, 29 Dec 22:05 IST] along with what we have now. Similarly find any such handles across categories."

Rules (same as CHANNEL_RULES): official/verified account only (verified badge + matching name + official bio; skip look-alikes), read-only (never follow, like, repost, reply, DM), posts of the last ~14 h (media ≤48 h), a post is a LEAD – the story still needs 2 reliable sources and is written in our own words; official video/photo is used with credit "<Owner> (X) • File video" (Kannada: "<ಸಂಸ್ಥೆ> (ಎಕ್ಸ್) • ಕಡತ ದೃಶ್ಯ"); fetch a single post with `python3 common/xpost.py <post URL> --dl <dir>`. Never a news outlet's account (DD News, ANI, PTI banned). A handle marked (verify) was added from knowledge: open it once, confirm badge + bio, then remove the mark; if it is not the official account delete the line.
Handles are checked in ONE pass per run (Chrome, or WebSearch `site:x.com <handle> <topic>` when Chrome is unavailable). Skip a category when there is no news in it today; never pad.

## Defence and security (military tests, exercises, procurement – high-interest, often first with video)
@DRDO_India (verified 29 Dec 2026: Pinaka LRGR max-range test, 12 s official video) · @adgpi (Indian Army) · @indiannavy · @IAF_MCC (Air Force) · @SpokespersonMoD (MoD) · @DefenceMinIndia (verify) · @IndiaCoastGuard (verify) · @HQ_IDS_India (verify) · @BSF_India (verify) · @crpf_india (verify) · @NSGCommando (verify)

## Space, science, research and health
@isro · @INSPACeIND (IN-SPACe, verify) · @IndiaDST (Dept of Science & Technology, verify) · @CSIR_IND (verify) · @DBTIndia (verify) · @ICMRDELHI (verify) · @MoHFW_INDIA · @AIIMSNewDelhi (verify) · @iiscbangalore (verify) · @IMDWeather · @NCS_Earthquake (verify) · @moesgoi (Ministry of Earth Sciences, verify) · world: @NASA · @NASAJPL (verify) · @esa (verify) · @CERN (verify) · @WHO · @UNICEF (verify)

## Government, PM, ministries and diplomacy
@PMOIndia · @narendramodi · @rashtrapatibhvn (verify) · @PIB_India · @MEAIndia · @FinMinIndia (verify) · @HMOIndia (Home Ministry, verify) · @MIB_India (verify) · @mygovindia · @ECISVEEP · @NITIAayog (verify) · world: @WhiteHouse · @10DowningStreet · @EU_Commission · @UN · @IMFNews (verify) · @WorldBank (verify)

## Economy, markets, tax and business
@RBI · @SEBI_India (verify) · @NSEIndia (verify) · @BSEIndia (verify) · @IncomeTaxIndia (verify) · @CBIC_India (verify) · @DPIITGoI (verify) · company newsrooms only from their own verified handles when a story names the company

## Transport, infrastructure and utilities
@RailMinIndia · @AAI_Official (verify) · @MoCA_GoI (verify) · @MORTHIndia (verify) · @nhaiofficial (verify) · @OfficialDMRC (verify) · @IRCTCofficial (verify)

## Sports
@BCCI · @BCCIWomen · @ICC · @IPL · @Media_SAI (verify) · @IndiaSports (verify) · @TheHockeyIndia (verify) · @IndianFootball (verify) · @WeAreTeamIndia (verify) · @RCBTweets (verify) · @FIFAWorldCup (verify)

## Karnataka and Bengaluru (Kannada channel first, English only for India-wide stories)
@CMofKarnataka · @siddaramaiah · @DKShivakumar · @DgpKarnataka · @BlrCityPolice · @blrcitytraffic · @OfficialBMRCL · @GBA_office · @GBAChiefComm · @cpeastblr (East Bengaluru police, verified by Vijay 30 Dec 2026) · @comm_blr_south · @KarnatakaVarthe (verify) · @KSRTC_Journeys (verify) · @NammaBESCOM (verify)

## Entertainment (production houses and artists' own verified handles only; Kannada film news first)
@hombalefilms (verify) · @KRG_Studios (verify) · artists and studios named in a story: their own verified handle, same check

## Lead tip-off pages (news outlets - Vijay adds them as story LEADS, 30 Dec 2026 17:17)
- **Yahoo Finance (Facebook page, verified)** - https://www.facebook.com/share/1FsVnEjQUN/ - business/tech/markets headlines. It is a news outlet, so under the outlet-credit rule it is a TIP-OFF only: never credit it, never use its graphics/Getty photos/video; confirm every fact against the primary source (company blog, SEC filing, ministry) plus one more report, then use the primary source's own pictures or VNN Graphics cards.

## Adding handles
Vijay or any run may add a handle here after opening it and seeing the verified badge and an official bio. Keep this file the single list: both TASK_PROMPT files and the Research Desk point here.

## Single-source rule for government/official bodies (Vijay, 30 Dec 2026 16:48)
A post from the OFFICIAL handle of a government body (DRDO is the R&D wing of the Ministry of Defence, Govt of India; also ISRO, PIB, ministries, armed forces, state police) is itself the primary source. It does NOT need a second source to air. Use: research file with the post link and time, credit "<owner> (X) • File video", say "according to <owner>" in the text, no invented extra details. Second source is only needed for non-official handles.

## Handles Vijay shared 31 Dec 2026 00:48-01:07 IST (CHECK THESE EVERY SWEEP; he sends X links as news leads)
Official / verified (post is a primary source, add without asking, credit "<owner> (X) • File video"; Vijay said for his own Reels just "X Account • post"):
- @adgpi - ADG PI, Indian Army (official). 79th Army Day Parade, Bhopal, 15 Jan 2027.
- @DCPWestBCP - DCP West Division, Bengaluru City Police (official; Bengaluru edition first).
- @HQ_DG_NCC - National Cadet Corps (official). RDC 2027 / DG's word of the day.
- @IAF_MCC - Indian Air Force Media Co-ordination Centre (official). HADR Kashmir/Ladakh.
- @AshwiniVaishnaw - Union Minister of Railways, I&B, Electronics & IT (verified).
- @VSOMANNA_BJP - V. Somanna, Union MoS Jal Shakti and Railways (verified).
- @DoWRRDGR_MoJS - Ministry of Jal Shakti, DoWR RD&GR (official).
- @diprjk - Information & PR Department, J&K (official).
- @MPTourism - Madhya Pradesh Tourism, Govt of MP (official).
- @DrSJaishankar - Dr S Jaishankar, External Affairs Minister (verified).
- @nitin_gadkari - Nitin Gadkari, Union Minister of Road Transport & Highways (verified).
- @nhsrcl - NHSRCL, National High-Speed Rail Corporation Ltd (verified).
- @NHAI_Official - NHAI, National Highways Authority of India.
- @smritiirani - Smriti Irani, former Union Cabinet Minister, BJP National General Secretary (verified public figure; politics: neutral wording, facts only).
Lead tip-off X accounts (NOT official: use as leads only, verify the fact with an official source or a second report; never credit by name in Kannada captions, Vijay: "just say X Account • post"):
- @sanatan_kannada - campaign/advocacy account (e.g. #JusticeForShivakumar). Treat claims as the account's demand, not our stance.
- @major_pawan - Major Pawan Kumar (Retd), patriotic/Army clips; clips carry third-party creator credits, rights unknown.
Method for downloading X videos: claude/x-video-to-instagram-reel-31dec.md.
- @KarnatakaWorld — Karnataka Tourism (official; Vijay 31 Dec: for the India tourism special, club state-level tourism videos)
- @DCPCentralBCP — DCP Central Division, Bengaluru City Police (covers Brigade Road, MG Road, Church Street)
- @tourismbengal — West Bengal Tourism (official; Vijay 31 Dec, India tourism special)
