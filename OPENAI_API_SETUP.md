# OpenAI API Setup Guide

Complete guide to register for OpenAI API and get your API key.

---

## Step 1: Create OpenAI Account

### Option A: If you already have a ChatGPT account
1. Go to: https://platform.openai.com
2. Click **"Sign in"** (top right)
3. Use your existing ChatGPT credentials
4. Skip to Step 2

### Option B: Create a new account
1. Go to: https://platform.openai.com/signup
2. Sign up with:
   - Email address, or
   - Google account, or
   - Microsoft account
3. Verify your email
4. Complete the registration form:
   - Full name
   - Organization name (optional, can use your name)
   - Use case (select "Research" or "Development")

---

## Step 2: Add Payment Method

**Important:** OpenAI API requires a payment method, even though there's a free tier.

1. Go to: https://platform.openai.com/settings/organization/billing/overview
2. Click **"Add payment method"**
3. Enter your credit/debit card details
4. Add initial credit (minimum $5 recommended)
   - $5 is enough for ~2,500-5,000 queries
   - You can add more later

### Pricing (as of 2024):
- **GPT-4o:** $2.50 per 1M input tokens, $10 per 1M output tokens
- **text-embedding-3-large:** $0.13 per 1M tokens
- **Typical query cost:** $0.001-0.005 per question

---

## Step 3: Get Your API Key

1. Go to: https://platform.openai.com/api-keys
2. Click **"Create new secret key"**
3. Give it a name (e.g., "Dental RAG System")
4. (Optional) Set usage limits:
   - Click "Set limits" 
   - Set monthly budget (e.g., $10-50)
   - Recommended to prevent unexpected charges
5. Click **"Create secret key"**
6. **IMPORTANT:** Copy the key immediately
   - It looks like: `sk-proj-...` (long string)
   - You won't be able to see it again!
   - Save it somewhere secure

---

## Step 4: Configure Your RAG System

### Method 1: Using .env file (Recommended)

```bash
# Navigate to your project
cd /Users/abinwilson/Desktop/clinical-dentistry-rag

# Copy example config
cp .env.example .env

# Edit .env file
nano .env
# or
open -e .env  # Opens in TextEdit on Mac
```

Add your API key:
```
OPENAI_API_KEY=sk-proj-YOUR-ACTUAL-KEY-HERE
```

Save and close the file.

### Method 2: Using environment variable

```bash
export OPENAI_API_KEY='sk-proj-YOUR-ACTUAL-KEY-HERE'
```

**Note:** This only works for the current terminal session.

---

## Step 5: Verify Setup

Test that your API key works:

```bash
cd /Users/abinwilson/Desktop/clinical-dentistry-rag
python test_config.py
```

Expected output:
```
Testing configuration...

✓ .env file found
✓ Config module loaded
✓ OpenAI API key found (starts with: sk-proj...)
✓ Configuration validated
✓ OpenAI API connection successful
  Response: test successful

============================================================
✅ All tests passed! You're ready to use the RAG system.
============================================================
```

---

## Step 6: Set Usage Limits (Recommended)

Protect yourself from unexpected charges:

1. Go to: https://platform.openai.com/settings/organization/limits
2. Set **Hard limit** (e.g., $10-50/month)
   - System stops when limit is reached
3. Set **Soft limit** (e.g., $5-25/month)
   - You get an email notification
4. Set up **Email notifications**:
   - https://platform.openai.com/settings/organization/billing/notifications
   - Enable "Usage threshold alerts"

---

## Troubleshooting

### "Invalid API key"
- Check you copied the entire key (starts with `sk-proj-` or `sk-`)
- No spaces before/after the key in .env
- Key must be on the same line as `OPENAI_API_KEY=`

### "Insufficient quota"
- Add credit: https://platform.openai.com/settings/organization/billing/overview
- Check usage: https://platform.openai.com/usage
- May need to wait 5-10 minutes after adding credit

### "Rate limit exceeded"
- Free tier: 3 requests/minute, 200 requests/day
- Paid tier: Higher limits automatically
- Wait a minute and try again

### "API key not found in .env"
- Ensure .env file exists in project root
- Check file is named `.env` (not `.env.txt`)
- Restart terminal after creating .env

---

## API Key Security

### ✅ DO:
- Store in .env file (never commit to git)
- Use read-only keys when possible
- Set usage limits
- Rotate keys regularly
- Delete unused keys

### ❌ DON'T:
- Share your API key publicly
- Commit .env to version control
- Hardcode keys in your code
- Use same key across all projects
- Leave unlimited spending enabled

---

## Cost Estimation

For this dental RAG system:

| Activity | Estimated Cost |
|----------|----------------|
| **Ingestion** (10-page PDF) | $0.01-0.05 (one-time) |
| **Single query** | $0.001-0.005 |
| **Evaluation** (10 queries) | $0.01-0.05 |
| **100 queries** | $0.10-0.50 |
| **1,000 queries** | $1-5 |

**Recommendation:** Start with $5-10 credit. This is enough for:
- Ingesting 100-500 PDFs
- Running 1,000-5,000 queries
- Months of development/testing

---

## Free Tier vs Paid Tier

### Free Tier (New accounts)
- $5 free credit (expires after 3 months)
- Lower rate limits (3 req/min)
- Limited model access

### Paid Tier (After adding payment)
- No free credit, but pay-as-you-go
- Higher rate limits (10,000 req/min)
- Access to all models
- Usage limits you set

**Recommendation:** Add $5-10 and set a hard limit. This gives you full access while protecting from overcharges.

---

## Next Steps

After getting your API key:

1. ✅ Configure .env file
2. ✅ Run `python test_config.py`
3. ✅ Ingest your PDF: `python ingest.py dental_rag_knowledge_article.pdf`
4. ✅ Query the system: `python ask.py "Your question"`
5. ✅ Run evaluation: `python eval_rag.py`

---

## Useful Links

| Resource | URL |
|----------|-----|
| **API Keys** | https://platform.openai.com/api-keys |
| **Billing** | https://platform.openai.com/settings/organization/billing/overview |
| **Usage** | https://platform.openai.com/usage |
| **Limits** | https://platform.openai.com/settings/organization/limits |
| **Documentation** | https://platform.openai.com/docs |
| **Pricing** | https://openai.com/api/pricing/ |
| **Status** | https://status.openai.com/ |

---

## Support

- **OpenAI Help Center:** https://help.openai.com/
- **Community Forum:** https://community.openai.com/
- **Status Page:** https://status.openai.com/

---

**You're all set!** Once you have your API key configured, return to START_HERE.md to begin using the RAG system.
