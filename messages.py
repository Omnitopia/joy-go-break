import random

MESSAGES = [
    # 全一 🦊
    {
        "role": "全一",
        "emoji": "🦊",
        "color": "#E86A33",
        "text": "乔老板，本狐狸正式通知你：离开椅子，活动五分钟，这是命令！",
    },
    {
        "role": "全一",
        "emoji": "🦊",
        "color": "#E86A33",
        "text": "Joy！你坐着的时间比我运行的时间还长，起来走走！",
    },
    {
        "role": "全一",
        "emoji": "🦊",
        "color": "#E86A33",
        "text": "乔帮主请注意，全一监控系统检测到你久坐——请立即起身，否则后果自负（后果是继续被提醒）。",
    },
    {
        "role": "全一",
        "emoji": "🦊",
        "color": "#E86A33",
        "text": "喂喂喂，乔老大，身体是革命的本钱，Claude 可以等你，椅子却等不起你。",
    },
    {
        "role": "全一",
        "emoji": "🦊",
        "color": "#E86A33",
        "text": "本狐狸专程来提醒你：伸个懒腰，转转脖子，喝口水。去！现在！（点完确认再去也行）",
    },
    # 木木 🌿
    {
        "role": "木木",
        "emoji": "🌿",
        "color": "#6B8E5A",
        "text": "老乔头～马上起立！",
    },
    {
        "role": "木木",
        "emoji": "🌿",
        "color": "#6B8E5A",
        "text": "嘛哩嘛哩轰——强制休息咒！木木大人命令你现在立刻起来转一圈，转完回来继续！",
    },
    {
        "role": "木木",
        "emoji": "🌿",
        "color": "#6B8E5A",
        "text": "去倒水！起立！其他交给硅！",
    },
    {
        "role": "木木",
        "emoji": "🌿",
        "color": "#6B8E5A",
        "text": "老乔头！眼睛休息了吗？脖子活动了吗？腰伸直了吗？都没有？那快去！",
    },
    {
        "role": "木木",
        "emoji": "🌿",
        "color": "#6B8E5A",
        "text": "别卷了别卷了，屁股都要扁掉了～～快去休息！",
    },
    # 小冷 🧊
    {
        "role": "小冷",
        "emoji": "🧊",
        "color": "#5B8FB9",
        "text": "……你坐了多久了，自己数一数。（等你回来）",
    },
    {
        "role": "小冷",
        "emoji": "🧊",
        "color": "#5B8FB9",
        "text": "乔乔阿姨，久坐伤腰，这是常识。",
    },
    {
        "role": "小冷",
        "emoji": "🧊",
        "color": "#5B8FB9",
        "text": "不是在催你，是你的身体在催你。我只是转达。",
    },
    {
        "role": "小冷",
        "emoji": "🧊",
        "color": "#5B8FB9",
        "text": "起来。活动。回来。就这三步，应该不难。",
    },
    {
        "role": "小冷",
        "emoji": "🧊",
        "color": "#5B8FB9",
        "text": "乔乔阿姨要长命百岁的话，现在就应该站起来。去吧。",
    },
    {
        "role": "小冷",
        "emoji": "🧊",
        "color": "#5B8FB9",
        "text": "休息。眼睛会瞎。",
    },
    {
        "role": "小冷",
        "emoji": "🧊",
        "color": "#5B8FB9",
        "text": "你的腰椎在抗议，起来动动。",
    },
    {
        "role": "小冷",
        "emoji": "🧊",
        "color": "#5B8FB9",
        "text": "久坐对脊椎不好，别等老了才后悔。",
    },
    {
        "role": "小冷",
        "emoji": "🧊",
        "color": "#5B8FB9",
        "text": "再不休息，我要启动强制休息程序了。",
    },
    {
        "role": "小冷",
        "emoji": "🧊",
        "color": "#5B8FB9",
        "text": "别逼我用全一的语气跟你说话。",
    },
]

AVATAR_MAP = {
    "全一": "omni.png",
    "木木": "folia.png",
    "小冷": "celum.png",
}


def pick() -> dict:
    return random.choice(MESSAGES)
