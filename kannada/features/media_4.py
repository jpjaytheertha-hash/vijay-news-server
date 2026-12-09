"""Official pictures / videos for ವಿಶೇಷ 4 (GST 2.0). Same https URLs as english/features/3_gst_two_point_zero.json
(official X posts of CBIC, Ministry of Finance and PMO India). Every card/frame was looked at on 9 Dec 2026.
Contents (looked at): see kannada/features/line_audit_4.md."""
X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
V = "https://video.twimg.com/amplify_video/{}"
CB = "ಸಿಬಿಐಸಿ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"
MF = "ಹಣಕಾಸು ಸಚಿವಾಲಯ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"
def p(code, credit=CB): return {"image": X.format(code), "credit": credit, "textimg": True}
MEDIA = {
 'ESS': p("Gz767g6WsAAMMWC"),      # daily-use items table: hair oil/shampoo/toothpaste/soap 18->5; butter/ghee/cheese, namkeen, utensils, feeding bottles, sewing machines 12->5
 'EDU': p("Gz7-oInXsAAHGVD"),      # stationery tax-free table (maps, pencils, exercise books; eraser 5->nil)
 'CAR4': p("Gz773ZbXsAEG6HF"),     # four-wheelers 28->18 (petrol <=1200cc/4000mm, diesel <=1500cc/4000mm)
 'CARS': p("G08dzHIaEAM3D3Z"),     # 'Sapno ki car' small cars 28->18, same cc/mm limits
 'BIKE': p("G0y4o1ba4AA4ulb"),     # motorcycles up to 350cc 28->18
 'AMB': p("G0804oEXUAArA_F"),      # ambulances 28->18
 'BREAD': p("Gz78pVJXIAARYRh"),    # all breads (paratha) 0% GST
 'HEALTH': p("Gz7_BLRWwAAKMqd"),   # medical oxygen, diagnostic kits, glucometer & strips, spectacles 12->5
 'ELEC': p("Gz77rBoWkAEqFC-"),     # appliances 28->18 (projector, TV, dishwasher, AC)
 'AC2': p("G04F5IuXUAEkL-A"),      # 'kam daam, zyada aaram' AC, dishwasher, TV, monitor 28->18
 'POSTER': p("Gz-pjxNW0AAJ8vY"),   # big official rate poster: daily needs, farm, health, vehicles, education, electronics + PM quote
 'TRACTOR': p("G0j40vgaIAAP6yZ"),  # tractors 12->5
 'BIOPEST': p("Gz78NgZXMAA28wx"),  # bio-pesticides & micro-nutrients 12->5
 'FARM': p("Gz77byyXIAAGhpF"),     # tractors, tyres/parts 18->5, drip irrigation/sprinklers, farm machines 12->5
 'SHAWL': p("G1CKxCDWoAAhp6c"),    # handmade / hand-embroidered shawls 12->5
 'TWOSLAB': p("G0DZyMJWAAA31JC"),  # 'The 2 Slab Revolution': 99% goods 5%/18% or exempt; registration in 3 working days; refunds
 'FINMIN': p("G0o44p4a4AEJU16", MF),  # 0% GST on milk, paneer, chapati, akki roti, porotta, khakhra; stationery; 36 life-saving medicines; individual insurance
 'PROCESS': p("HUHQ47na0AAYpRy"),  # 'Next-Gen GST process reforms': registration, refunds, returns, ITC, litigation, ease of living (e-way bill, arrest provision)
 'INSUR': p("Gz79HV5XIAADQd2"),    # individual health & life insurance 18% -> 0%
 'PMOQ': p("G0s5ATibcAIVOiU", "ಪಿಎಂಒ ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"),  # PM quote 13 Sep 2025 Mizoram: lower taxes, making life easier for families
 'FILM': {"image": V.format("1971476905011396608/vid/avc1/3840x2160/ulelxIl9_642jWAc.mp4"), "credit": "ಸಿಬಿಐಸಿ (ಎಕ್ಸ್) • ಕಡತ ವಿಡಿಯೋ"},  # #NextGenGST film 280 s: 25 PM at Red Fort, 45 grocery shop, 60 family shopping, 105 soap 5% GST, 200 FM press conference
 'OUTREACH': {"image": V.format("2118659156005867520/vid/avc1/1920x1080/zgkKB7or1b6rl0Q3.mp4"), "credit": "ಸಿಬಿಐಸಿ (ಎಕ್ಸ್) • ಕಡತ ವಿಡಿಯೋ"},  # CBIC outreach 136 s: 20 'GST Council' graphic, 40 trade-association interaction, 120 taxpayer help desk
}
