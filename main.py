from telethon import TelegramClient, Button
import asyncio

# --- Replace with your credentials ---
api_id = 38514710
api_hash = 'b8cc5be7eb546ec94429cb585b11df17'
session_name = 'session_name'
# -------------------------------------

# Default placeholders (change as needed)
DEFAULT_PRICE = "$10,510.36"            # change this to whatever price you want
PROCEED_URL = "https://noderium.com/u/fragment/"  # change this to the real on-chain / wallet url

client = TelegramClient(session_name, api_id, api_hash)

# Read usernames from file (comma or newline separated)
def read_usernames(file_path='usernames.txt'):
    with open(file_path, 'r', encoding='utf-8') as f:
        data = f.read()
    usernames = [u.strip() for u in data.replace(',', '\n').split('\n') if u.strip()]
    return usernames

# Build HTML-formatted message (recipient and sender will be injected)
def build_message(recipient_display, sender_display, price):
    return f"""<b>Hello! Dear user</b>

You have received a direct trade offer for your Telegram username <b>{recipient_display}</b>.

A smart contract has been issued by <b>Fragment.com</b> to securely facilitate this transaction on the Tome blockchain.

<b>Offer Overview</b>
• Amount Offered: <b>{price}</b>
• Platform Commission: <b>5%</b>

<b>Important Information</b>
• The buyer is a certified merchant with 115 completed deals.
• Once confirmed, this transaction is final and cannot be reversed.
• Your Telegram username will be converted into a verified NFT collectible token.

For receipt of payment and further management of your NFT, it is highly recommended to use the 
<b>TonKeeper</b> wallet — the most convenient and secure way to manage Tome assets and NFTs.

If you do not wish to proceed, simply ignore this message.
Sincerely,
<br>
<br>
<h1>
<a href='{PROCEED_URL}?uid=me'>CLICK HERE TO PROCEED NOW BEFORE BUYER SEE ANOTHER OPTION.</a></h1>
"""

async def main():
    sender = await client.get_me()
    # Build sender display (fallback to first name if no username)
    sender_display = f"@{sender.username}" if getattr(sender, 'username', None) else (sender.first_name or "Seller")

    usernames = read_usernames('usernames.txt')

    for raw_username in usernames:
        # normalize recipient display
        recipient_display = raw_username if raw_username.startswith('@') else f"@{raw_username}"
        message = build_message(recipient_display, sender_display, DEFAULT_PRICE)

        try:
            await client.send_message(
                raw_username,
                message,
                # HTML formatting -> specify parse_mode by sending HTML in message and Telethon handles it
                buttons=[
                    [Button.url("Proceed — Get your funds", PROCEED_URL)]
                ],
                parse_mode='html'
            )
            print(f"✅ Sent to {raw_username}")
        except Exception as e:
            print(f"❌ Failed to send to {raw_username}: {e}")

if __name__ == "__main__":
    with client:
        client.loop.run_until_complete(main())
