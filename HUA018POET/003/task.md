先以宋词三百首.docx，宋词三百首.pdf为主要内容进行，再以子目录中词扩充进来
，词牌名和作者分别
按E:\1work\txt-xiexi\HUA018POET\003\002ci中文件名中的词牌名顺序排序

按E:\1work\txt-xiexi\HUA018POET\003\001ci中文件名中的作者名顺序排序，
结果是以bat文件配置，打开ip:端口运行。



模仿 YouTube 这种复杂的平台，核心在于它的**响应式网格布局**、**侧边栏导航**以及**顶部搜索栏**。以下是为你准备的高级提示词，你可以直接发送给 AI 来生成代码。

To mimic a complex platform like YouTube, the core lies in its **responsive grid layout**, **sidebar navigation**, and **top search bar**. Here are the advanced prompts you can use to generate the code.
侧边栏：首页、热度、词牌名、作者、名句、
---
主任务是把诗词，山水图内容（在“诗词图片汇总”目录中）放到和YouTube相似的一个网页平台（生成放到这个目录）。
侧边栏：首页、最近（最近点击过）、词牌名、作者
主内容区：按热度排列，小图：简约、山水小图，大图：有动画（ppt风格）开始，最后全景山水背景，字大号，简体字

### 1. 结构化复刻提示词 (Structural Mimicry Prompt)

> **提示词 (Prompt):**
> 请帮我制作一个模仿 YouTube 首页布局的本地 HTML 页面。
> * **顶部栏 (Header):** 左侧是 Logo 占位符，中间是一个圆角的搜索栏，右侧是头像和通知图标。
> * **侧边栏 (Sidebar):** 包含首页、短视频、订阅等图标和文字，且在移动端可以折叠。
> * **主内容区 (Main Content):** 顶部有一排分类标签（如：全部、音乐、游戏、直播）。下方是一个响应式的视频网格，每个卡片包含缩略图、标题、频道名和观看次数。
> * **技术要求:** 使用 Tailwind CSS (CDN) 进行布局，确保页面在不同屏幕尺寸下都能自适应。
>
> Please create a local HTML page that mimics the YouTube homepage layout.
> * **Header:** Logo placeholder on the left, a rounded search bar in the middle, and profile/notification icons on the right.
> * **Sidebar:** Icons and labels for Home, Shorts, and Subscriptions; make it collapsible on mobile.
> * **Main Content:** A row of category chips (e.g., All, Music, Gaming) at the top. Below that, a responsive video grid where each card has a thumbnail, title, channel name, and view count.
> * **Tech Requirements:** Use Tailwind CSS (CDN) for styling and ensure full responsiveness.

---

### 2. 交互与动效提示词 (Interaction & Animation Prompt)

> **提示词 (Prompt):**
> 为上面的 YouTube 模板添加以下交互效果：
> * **悬停效果 (Hover):** 当鼠标悬停在视频缩略图上时，卡片轻微放大。
> * **深色模式 (Dark Mode):** 默认使用深色主题（背景 #0f0f0f），文字为白色。
> * **搜索反馈:** 点击搜索框时，边框颜色发生变化。
> * **单文件:** 所有 CSS 和简单的 JavaScript 逻辑都写在一个 HTML 文件内。
>
> Add the following interactions to the YouTube template:
> * **Hover Effects:** Slightly scale up the video card when the mouse hovers over the thumbnail.
> * **Dark Mode:** Use a dark theme by default (Background: #0f0f0f) with white text.
> * **Search Feedback:** Change the border color when the search input is focused.
> * **Single File:** Include all CSS and simple JavaScript logic within one HTML file.

---

### 3. 本地可运行的精简代码框架 (Minimal Local Template)

你可以先尝试运行这个基础框架，它已经搭建好了 YouTube 的核心比例：

You can try running this basic framework first; it has the core proportions of YouTube set up:

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Local Video Hub</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        body { background-color: #0f0f0f; color: white; }
        .video-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 16px; }
    </style>
</head>
<body>
    <nav class="flex justify-between items-center p-4 sticky top-0 bg-[#0f0f0f] z-50">
        <div class="flex items-center gap-4">
            <span class="text-2xl">☰</span>
            <div class="font-bold text-xl">YouTube-Clone</div>
        </div>
        <div class="w-1/3 flex">
            <input type="text" placeholder="搜索" class="w-full bg-[#121212] border border-gray-700 rounded-l-full px-4 py-2 focus:outline-none focus:border-blue-500">
            <button class="bg-[#222222] border border-l-0 border-gray-700 px-6 py-2 rounded-r-full">🔍</button>
        </div>
        <div class="flex gap-4">🔔 👤</div>
    </nav>

    <div class="flex">
        <aside class="w-64 p-4 hidden md:block">
            <div class="space-y-4">
                <div class="bg-[#272727] p-2 rounded-lg">🏠 首页 (Home)</div>
                <div class="p-2 hover:bg-[#272727] rounded-lg cursor-pointer">🎬 Shorts</div>
                <div class="p-2 hover:bg-[#272727] rounded-lg cursor-pointer">📺 订阅 (Subs)</div>
            </div>
        </aside>

        <main class="flex-1 p-6">
            <div class="video-grid">
                <script>
                    for(let i=0; i<8; i++) {
                        document.write(`
                            <div class="cursor-pointer group">
                                <div class="bg-gray-800 aspect-video rounded-xl mb-3 overflow-hidden">
                                    <img src="https://picsum.photos/seed/${i+10}/400/225" class="w-full h-full object-cover group-hover:scale-105 transition-transform">
                                </div>
                                <div class="flex gap-3">
                                    <div class="w-10 h-10 rounded-full bg-gray-600 shrink-0"></div>
                                    <div>
                                        <h3 class="font-semibold line-clamp-2 text-sm">这是一个模拟视频标题 | This is a mock video title ${i+1}</h3>
                                        <p class="text-gray-400 text-xs mt-1">Channel Name</p>
                                        <p class="text-gray-400 text-xs">10万次播放 • 3小时前</p>
                                    </div>
                                </div>
                            </div>
                        `);
                    }
                </script>
            </div>
        </main>
    </div>
</body>
</html>
```

### 💡 建议 (Tips)
* **图片资源:** 代码中我使用了 `picsum.photos` 随机生成缩略图，你可以换成你自己的本地图片路径。
* **Image Resources:** I used `picsum.photos` for random thumbnails; feel free to replace them with local image paths.
* **功能扩展:** 你可以问 AI：“如何在这个页面点击视频时，弹出一个视频播放窗口？”
* **Expansion:** You can ask: "How can I make a video player modal pop up when a card is clicked?"