# Rollback: going back to "Vijay News" (Kannada) if the VNN rebrand goes wrong

Vijay, 30 Nov 2026 12:00: "if anything goes wrong, we should be able to revert back to vijay news as we had till
yesterday. i will say back up to old, then do that." When Vijay says **"back up to old"** (or "back to Vijay News"),
Claude does the steps below for the Kannada channel. The English project chat does the same for English with its own
backup.

## What is kept safe
- **On-air files:** release `vijay-news-backup-kannada` holds an exact copy of `kannada-live` as on air before VNN: the bulletin, promo, civic promo, AI promos, Shorts and status. It is made by the workflow "Kannada – backup old Vijay News (pre-VNN)". The first backup is never overwritten.
- **Code:** that release's tag points at main `94847a1` (30 Nov 2026), the last commit before any VNN change. The VNN work reaches main as one merge commit, so one `git revert -m 1 <merge>` undoes it.
- **Scheduled tasks:** the old names and prompts of the Kannada tasks are saved in the project doc `claude/vnn-rebrand.md` ("Old Kannada task prompts").

## Steps (about 10 minutes, the stream is never stopped)
1. **On air at once:** run the workflow "Kannada – restore old Vijay News (rollback)" with confirm = `BACK TO VIJAY NEWS`. It copies the backup files into `kannada-live`, and the Oracle stream switches within about 3 minutes.
2. **Code:** on main, run `git revert -m 1 <VNN merge commit>` and push. The next edition then renders with the old logo, the "ವಿಜಯ್ ನ್ಯೂಸ್" greeting and sign-off, and the old presenter clip. Leave `kannada/bulletin.json` news content as it is; only the brand goes back.
3. **Scheduled tasks:** put back the old names and prompts from the project doc. Times and on/off states are never touched.
4. **Check:** look at a live frame on youtube.com/@VijayNewsKannada/live for the old logo and old bug, and listen to the intro for "ವಿಜಯ್ ನ್ಯೂಸ್‌ಗೆ ಸ್ವಾಗತ".
5. **Tell Vijay** what is back. The hand changes he made himself (YouTube name or handle, social names) he reverts himself.
