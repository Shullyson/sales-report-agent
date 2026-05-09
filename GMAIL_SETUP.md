# Email Setup Guide for Gmail

## Issue
Gmail rejected the login with error: "Username and Password not accepted"

This happens when:
1. 2-Factor Authentication (2FA) is enabled on your Gmail account
2. You're using your regular password instead of an App Password

## Solution: Create a Gmail App Password

### Step-by-Step:

1. **Go to Google Account Settings**
   - Visit: https://myaccount.google.com/

2. **Enable 2-Step Verification (if not already done)**
   - Left menu → Security
   - Find "2-Step Verification"
   - Click "Enable 2-Step Verification" and follow prompts

3. **Create App Password**
   - After 2FA is enabled, go back to Security page
   - Scroll to "App passwords" (appears below 2-Step Verification)
   - Select: Device = "Windows Computer" (or your device)
   - Select: App = "Mail"
   - Google will generate a 16-character password like: `xxxx xxxx xxxx xxxx`

4. **Update .env file**
   - Copy the generated App Password
   - Edit `.env` file and replace `EMAIL_PASSWORD` with it
   - Example: `EMAIL_PASSWORD=abcd efgh ijkl mnop`
   - Remove spaces if Gmail complains

5. **Test**
   - Run: `TEST_MODE=true python main.py`
   - Should succeed now!

## Alternative: Use Gmail "Less Secure App" (Not Recommended)

If you don't have 2FA enabled:
1. Visit: https://myaccount.google.com/lesssecureapps
2. Turn ON "Allow less secure app access"
3. Use your regular Gmail password in .env

**⚠️ Warning**: This is less secure. App Passwords are recommended.

## Troubleshooting

**Still getting "Username and Password not accepted"?**
- Check for extra spaces in the password
- Verify EMAIL_SENDER matches the Gmail account
- Try removing spaces from the 16-char app password

**Can't find "App passwords" option?**
- You need 2-Step Verification enabled first
- Go to Security → 2-Step Verification → Complete setup

**For non-Gmail accounts:**
- Use your email provider's SMTP server (change "smtp.gmail.com")
- Most require app passwords or specific SMTP credentials
