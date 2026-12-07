# Publishing a Short to AI Pulse

Studio: https://studio.youtube.com/ on browser config-b (the official channel account, signed in on config-b; the channel is AI Pulse on YouTube).

Known trap: /videos/upload now redirects to the Content page, and its default "Videos" tab is empty because the channel is all Shorts, so it shows "No content available". This is not a blank page and not a broken session. The "Upload videos" button on the dashboard is also covered by another element and does nothing.

Steps:
1. Fresh lease on config-b, open https://studio.youtube.com/. Wait 5s and read the page again before deciding it is blank.
2. Click "Create" in the header (not "Upload videos") -> "Upload videos". Wait for the dialog with "Drag and drop video files to upload" and "Select files".
3. upload-file on the ref of the "Select files" button with the video path (the real input is hidden). Wait for "Upload complete" and "Finished processing".
4. Details tab: change the title (it is auto-filled from the filename), paste the description from the publish sheet, click the "No, it's not made for kids" radio (required) -> Next.
5. Video elements -> Next. Checks -> wait for "Checks complete. No issues found." -> Next.
6. Visibility -> Public -> Save. Success marker: "All changes saved".
7. Verify on the Content page or at youtube.com/shorts/<id>.

Altered content = Yes on these Shorts. Check the Content page first so nothing gets uploaded twice. 1-3 uploads a day is safe; heavy automation risks a flag.

YouTube Data API v3 was evaluated and is not usable from the agent environment: it needs a runner with network access plus an OAuth refresh token, and a personal-Gmail OAuth app in testing mode expires refresh tokens after 7 days.
