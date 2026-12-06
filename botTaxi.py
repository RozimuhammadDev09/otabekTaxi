import re
import html
import asyncio
from collections import OrderedDict
from telethon import TelegramClient, events, errors
from telethon.tl import types
from telethon.sessions import StringSession

# =================== TELEGRAM API ===================
api_id = 38017100
api_hash = '0d1ee14a452e04c86c4dd37709bb7a2f'

# =================== TELEGRAM CLIENT ===================
from telethon.sessions import StringSession

SESSION = "1ApWapzMBu6JD6dHiEsMSiQbtCXvEO-iWq2tcboNf_7fQegMZDMiHy5zeOvM4u6LaE-ug5Axd4ZYL3qnTYLZjreka3VdDS4vtg1ImNDi_Rs2XS8Fc6odRGg-PL6CgaMm4nQPH_sPW4Tf7FeRnLdy_A-qMifijbRP5KGXRs5LDJsqxHTFKJe--V-0H-URiKWCJUU1V318zib8AprvmYK76eWgnfX_SYTj5GNi3-Usdp5Q6VvvxohzxRK7vVrsIquOeUiEThGlDXiSQzBIz8Q6TvYErCmsK_OEHPeFhAneMIsegnqmwlN1vV3l0NOQt2Qi_eYCdZmdu-FoYej9WGBp8dSSYOJPaOQE="
client = TelegramClient(
    StringSession(SESSION),
    api_id,
    api_hash,
    device_model="PC 64bit",
    system_version="Windows 10",
    app_version="Telegram 9.12.1",
    entity_cache_limit=50000
)
# =================== SKIP CHAT ID ===================
SKIP_CHAT_IDS = [
    -1003918106814
]

# =================== TARGET CHAT ID ===================
TARGET_CHAT_IDS = [
    -1003918106814
]

# =================== KALIT SO‘ZLAR ===================
KEYWORDS = [
    # odam bor
    'odam bor','odambor','odam bor ekan','odam bor edi','odam borakan',
    'bitta odam bor','ikkita odam bor','uchta odam bor',"to'rtta odam bor",'tortta odam bor',
    'komplek odam bor','komplekt odam bor','kompilek odam bor','kampilek odam bor',
    '1ta odam bor','2ta odam bor','3ta odam bor','4ta odam bor',
    'odam bor 1','odam bor 2','odam bor 3','odam bor 4',
    'rishtonga odam bor','toshkentga odam bor',"toshkendan farg'onaga odam bor",
    'тўрта одам бор','одам бор','комплект одам бор','компилект odam бор','кампилек одам бор',
    'towga 1kishi', 'toshkentga 1kishi', "farg'onaga 1kishi", 'rishtonga 1kishi', '1kishi bor',
    'towga 2kishi', 'toshkentga 2kishi', "farg'onaga 2kishi", 'rishtonga 2kishi', '2kishi bor',
    'towga 3kishi', 'toshkentga 3kishi', "farg'onaga 3kishi", 'rishtonga 3kishi', '3kishi bor',
    'towga 4kishi', 'toshkentga 4kishi', "farg'onaga 4kishi", 'rishtonga 4kishi', '4kishi bor',
    'машина бор','одам бор эди','одам бор экан','одам бор 1','одам бор 2','одам бор 3','одам бор 4',
    'битта одам бор','иккита одам бор','учта одам бор','комплек одам бор','1та одам бор','2та одам бор',
    '3та одам бор','4та одам бор', 'toshkentdan bir kishi', 'rishtonga bir kishi', '1 ta qiz bor', 'ayol kishi bor mashina sorashyabdi',
    'Chirchiqdan 1 kishi', 'Yangiyuldan 1 kishi', 'Zangiotadan 1 kishi', 'Qibraydan 1 kishi', '1 kishi bor',
    '2-ta odam bor', '2-kishi bor', '3-ta odam bor', '3-kishi bor', '4-ta odam bor', '4-kishi bor',
    '2-ta kishi bor', '3-ta kishi bor', '4-ta kishi bor', '2-ta ayolkishi bor', '3-ta ayolkishi bor', '4-ta ayolkishi bor', "odam.bor", 
    
    # mashina kerak
    'mashina kerak','mashina kere','mashina kerek','mashina kera','mashina keraa',
    'bagajli mashina kerak','bosh mashina kerak','bosh mashina bormi','boshi bormi',
    'mashina izlayapman','mashina topaman','mashina kerak edi',
    'машина керак','багажли машина керак','бош машина керак','машина кере','машina кераа',

    # pochta bor
    'pochta bor','pochta kerak','pochta ketadi','pochta olib ketadi','pochta bormi',
    'почта бор','почта кетади','почта керак','почта олиб кетади',
    'тошкентга почта бор','тошкентдан почта бор','риштонга почта бор','риштондан почта бор',
    # dostavka
    'dastavka bor','dostavka bor','dastafka','dastafka bor',
    'доставкa бор','даставка бор','доставка бор','доставкa керак',
    "Toshkentdan Rishtonga 1odam bor", '1odam bor', '1ta kamla', 'bitta kamlarga', '1ta kamlarga',
    '1 ta kamlarga', '2kiwimiz', "bagajga yuk bor", '2kishimiz', "2 kiwimiz", "2 kishimiz", "2kiwimiz", 
    "3kiwimiz", "3 kiwimiz", "3 kishimiz", "3kishimiz", "4kishimiz", "4kiwimiz", "4 kishimiz", "4 kiwimiz",
    "Toshkentga 1kishi", "Toshkenga 1kishi", "Rishtonga 1kishi", "Rishotondan 1kiwi", "poshta  bor", "moshina kerak",
    "ayollar bor mashina kerak", "ayollar bor moshina kerak", "Toshkentga 1ta odam bor", "1 ta qiz bola bor", "qiz bola bor",
    "1ta qiz bor", "1ta qiz bola bor", 'одам бор',
    'одам бор экан','одам бор эди','битта одам бор','иккита одам бор','учта одам бор','тўртта одам бор','1та одам бор','2та одам бор','3та одам бор','4та одам бор','одам бор 1','одам бор 2','одам бор 3','одам бор 4',

    'комплек одам бор','комплект одам бор','компилек одам бор','кампилек одам бор',

    'риштонга одам бор','тошкентга одам бор','тошкентдан фарғонага одам бор','тошкентга 1 киши','риштонга 1 киши','фарғонага 1 киши','1 киши бор','2 киши бор','3 киши бор','4 киши бор',
    'чирчиқдан 1 киши', 'янгийўлдан 1 киши', 'зангиотадан 1 киши', 'қибрайдан 1 киши' 
]

KEYWORDS_RE = re.compile("|".join(re.escape(k) for k in KEYWORDS), re.IGNORECASE)

# =================== TELEFON REGEX ===================
PHONE_RE = re.compile(
    r'(?<!\d)(?:\+?998[\s\-\(\)]*(?:\d[\s\-\(\)]*){9}|\(?(?:9\d|88|7[017]|5[05]|33|20)\)?[\s\-]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2})(?!\d)'
)

def normalize_phone(raw):
    digits = re.sub(r'\D', '', raw)
    if digits.startswith('998') and len(digits) >= 12:
        return '+' + digits[:12]
    if len(digits) == 9:
        return '+998' + digits
    return None

def get_username(entity):
    username = getattr(entity, 'username', None)
    if username:
        return username
    for item in getattr(entity, 'usernames', None) or ():
        if getattr(item, 'active', True) and getattr(item, 'username', None):
            return item.username
    return None

def build_message_text(text, group_display, owner_display, phone_display, profile_link):
    header = "🔈  <b>XAMROH TAXI</b>\n\n📝 <b></b> "
    footer = (
        f"\n\n📍  <b>Guruh:</b> {group_display}\n\n"
        f"👤 <b></b> {owner_display}\n\n"
        f"📞 <b></b> {phone_display}\n\n"
        f"👉🏻 <b></b> {profile_link}"
    )
    max_body_len = 4096 - len(header) - len(footer)
    safe_text = html.escape(text)
    if len(safe_text) > max_body_len:
        limit = max(0, max_body_len - 3)
        trimmed = text[:limit]
        while trimmed and len(html.escape(trimmed)) + 3 > max_body_len:
            trimmed = trimmed[:-1]
        safe_text = (html.escape(trimmed) + "...") if max_body_len >= 3 else ""
    return header + safe_text + footer

# =================== STATE & QUEUE ===================
SEND_INTERVAL = 3.1
SYNC_INTERVAL = 25
MAX_PROCESSED_CACHE = 10000

send_queue = None
last_top_msg = {}
processed_msgs = OrderedDict()

def mark_processed(chat_id, msg_id):
    key = (chat_id, msg_id)
    if key in processed_msgs:
        return False
    processed_msgs[key] = True
    if len(processed_msgs) > MAX_PROCESSED_CACHE:
        processed_msgs.popitem(last=False)
    return True

async def process_message(msg):
    try:
        if not isinstance(msg, types.Message):
            return
        if not (msg.is_group or msg.is_channel):
            return

        chat_id = msg.chat_id
        if not chat_id:
            return

        if msg.id > last_top_msg.get(chat_id, 0):
            last_top_msg[chat_id] = msg.id

        if chat_id in SKIP_CHAT_IDS or getattr(msg, 'out', False):
            return

        if not mark_processed(chat_id, msg.id):
            return

        text = msg.raw_text
        if not text or not KEYWORDS_RE.search(text):
            return

        try:
            chat = await msg.get_chat()
        except Exception:
            chat = getattr(msg, 'chat', None)

        try:
            sender = await msg.get_sender()
        except Exception:
            sender = getattr(msg, 'sender', None)

        group_name = getattr(chat, 'title', None) or 'Nomaʼlum guruh'
        safe_group_name = html.escape(group_name)
        chat_username = get_username(chat)
        if chat_username:
            group_link = f"https://t.me/{chat_username}/{msg.id}"
            group_display = f"<a href='{group_link}'>{safe_group_name}</a>"
        elif isinstance(chat, types.Channel) or str(chat_id).startswith('-100'):
            internal_id = getattr(chat, 'id', None) or str(chat_id).replace('-100', '', 1)
            group_link = f"https://t.me/c/{internal_id}/{msg.id}"
            group_display = f"<a href='{group_link}'>{safe_group_name}</a>"
        else:
            group_display = safe_group_name

        username = get_username(sender)
        owner_display = f"@{html.escape(username)}" if username else "Berkitilgan"

        raw_sender_id = getattr(sender, 'id', None) or getattr(msg, 'sender_id', None)
        is_user_sender = (
            isinstance(sender, types.User)
            or (raw_sender_id and raw_sender_id > 0 and not isinstance(sender, (types.Channel, types.Chat)))
        )
        if is_user_sender and raw_sender_id:
            profile_link = f"<a href='tg://user?id={raw_sender_id}'>Profilga o‘tish</a>"
        elif username:
            profile_link = f"<a href='https://t.me/{username}'>Profilga o‘tish</a>"
        else:
            profile_link = "Berkitilgan"

        sender_phone = getattr(sender, 'phone', None)
        phone = normalize_phone(sender_phone) if sender_phone else None
        if not phone and getattr(msg, 'contact', None):
            contact_phone = getattr(msg.contact, 'phone_number', None)
            if contact_phone:
                phone = normalize_phone(contact_phone)
        if not phone:
            for m in PHONE_RE.finditer(text):
                phone = normalize_phone(m.group(0))
                if phone:
                    break

        phone_display = phone if phone else "Berkitilgan"

        message_text = build_message_text(
            text, group_display, owner_display, phone_display, profile_link
        )

        for target_id in TARGET_CHAT_IDS:
            await send_queue.put((target_id, message_text))

    except Exception as e:
        print("❌ Xatolik:", e)

# =================== HANDLER ===================
@client.on(events.NewMessage(incoming=True))
async def handler(event):
    await process_message(event.message)

# =================== SENDER WORKER ===================
async def sender_worker():
    last_sent_per_chat = {}
    while True:
        target_id, message_text = await send_queue.get()
        try:
            now = asyncio.get_running_loop().time()
            last_sent = last_sent_per_chat.get(target_id, 0)
            wait_needed = SEND_INTERVAL - (now - last_sent)
            if wait_needed > 0:
                await asyncio.sleep(wait_needed)

            while True:
                try:
                    await client.send_message(
                        target_id,
                        message_text,
                        parse_mode='html'
                    )
                    last_sent_per_chat[target_id] = asyncio.get_running_loop().time()
                    print(f"📨 Yuborildi → {target_id}")
                    break
                except errors.FloodWaitError as e:
                    wait_sec = e.seconds + 1
                    print(f"⏳ FloodWait ({target_id}): {wait_sec}s kutilmoqda...")
                    await asyncio.sleep(wait_sec)
                except (errors.ServerError, errors.TimedOutError) as e:
                    print(f"⚠️ Vaqtinchalik xatolik ({target_id}): {e}")
                    await asyncio.sleep(5)
                except Exception as e:
                    print("❌ Xatolik:", e)
                    break
        finally:
            send_queue.task_done()

# =================== DIALOG SYNC ===================
async def sync_dialogs(initial=False, limit=None):
    for archived in (False, True):
        try:
            async for d in client.iter_dialogs(limit=limit, archived=archived, ignore_migrated=True):
                if not (d.is_group or d.is_channel):
                    continue
                chat_id = d.id
                if chat_id in SKIP_CHAT_IDS:
                    continue

                top_id = d.message.id if d.message else 0
                if initial or chat_id not in last_top_msg:
                    last_top_msg[chat_id] = top_id
                    continue

                prev_id = last_top_msg[chat_id]
                if top_id > prev_id:
                    try:
                        missed = await client.get_messages(d.entity, min_id=prev_id, limit=50)
                        for m in reversed(missed):
                            await process_message(m)
                    except errors.FloodWaitError as e:
                        await asyncio.sleep(e.seconds + 1)
                    except Exception as e:
                        print(f"⚠️ Guruh sinxronizatsiya xatoligi ({chat_id}):", e)
                    if top_id > last_top_msg.get(chat_id, 0):
                        last_top_msg[chat_id] = top_id
        except errors.FloodWaitError as e:
            await asyncio.sleep(e.seconds + 1)
        except Exception as e:
            print("⚠️ Dialoglarni olishda xatolik:", e)

async def sync_groups_loop():
    cycle = 0
    while True:
        await asyncio.sleep(SYNC_INTERVAL)
        cycle += 1
        full_scan = (cycle % 12 == 0)
        await sync_dialogs(initial=False, limit=None if full_scan else 100)

# =================== START ===================
async def main():
    global send_queue
    send_queue = asyncio.Queue()
    await client.start()
    print("🚕 Taxi bot ishga tushdi...")
    await sync_dialogs(initial=True, limit=None)
    print(f"📡 {len(last_top_msg)} ta guruh/kanal kuzatilmoqda")
    sender_task = asyncio.create_task(sender_worker())
    sync_task = asyncio.create_task(sync_groups_loop())
    try:
        await client.run_until_disconnected()
    finally:
        sender_task.cancel()
        sync_task.cancel()

client.loop.run_until_complete(main())