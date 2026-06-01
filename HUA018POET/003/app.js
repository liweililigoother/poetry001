const EIGHT_MASTERS = ['韩愈', '柳宗元', '欧阳修', '苏洵', '苏轼', '苏辙', '王安石', '曾巩'];
const FAMOUS_QUOTES = [
    { text: '明月几时有，把酒问青天。', author: '苏轼', poem: '水调歌头' },
    { text: '问君能有几多愁？恰似一江春水向东流。', author: '李煜', poem: '虞美人' },
    { text: '寻寻觅觅，冷冷清清，凄凄惨惨戚戚。', author: '李清照', poem: '声声慢' },
    { text: '多情自古伤离别，更那堪，冷落清秋节！', author: '柳永', poem: '雨霖铃' },
    { text: '众里寻他千百度，蓦然回首，那人却在，灯火阑珊处。', author: '辛弃疾', poem: '青玉案·元夕' },
    { text: '无可奈何花落去，似曾相识燕归来。', author: '晏殊', poem: '浣溪沙' },
    { text: '人生如梦，一尊还酹江月。', author: '苏轼', poem: '念奴娇·赤壁怀古' },
    { text: '两情若是久长时，又岂在朝朝暮暮。', author: '秦观', poem: '鹊桥仙' },
    { text: '衣带渐宽终不悔，为伊消得人憔悴。', author: '柳永', poem: '蝶恋花' },
    { text: '此情无计可消除，才下眉头，却上心头。', author: '李清照', poem: '一剪梅' },
];
const FEATURED_AUTHORS = ['苏轼', '李清照', '辛弃疾', '李煜', '柳永', '晏殊', '欧阳修', '秦观'];
let db = null;
let currentView = 'home';
let filteredPoems = [];
let displayedCount = 0;
let catCount = 0;
const PAGE_SIZE = 8;
const CAT_PAGE_SIZE = 8;
const LOAD_MORE_THRESHOLD = 300;
let recentPoems = JSON.parse(localStorage.getItem('recent_poems') || '[]');
const illustrationBase = './other_images/';

let authorHeatMap = {};
let rhythmicHeatMap = {};
let currentHeroPoem = null;

function parseCSV(text) {
    const lines = text.trim().split('\n');
    const result = {};
    for (let i = 1; i < lines.length; i++) {
        const parts = lines[i].split(',');
        if (parts.length >= 3) {
            result[parts[1].trim()] = parseInt(parts[2].trim(), 10);
        }
    }
    return result;
}

function getImagePath(index) {
    const num = ((index % 195) + 1).toString().padStart(4, '0');
    return `${illustrationBase}other_${num}.png`;
}

function getAuthorImagePath(authorName) {
    return `${illustrationBase}人物肖像/${authorName}.png`;
}

function hideHomeExtras() {
    document.getElementById('home-hero').classList.add('hidden');
    document.getElementById('featured-authors').classList.add('hidden');
}

async function init() {
    try {
        document.getElementById('loading-tip').innerText = '正在加载第1块...';
        const c0 = await fetch('poetry_db_0.json').then(r => r.json());
        document.getElementById('loading-tip').innerText = '正在加载第2块...';
        const c1 = await fetch('poetry_db_1.json').then(r => r.json());
        document.getElementById('loading-tip').innerText = '正在加载第3块...';
        const c2 = await fetch('poetry_db_2.json').then(r => r.json());
        document.getElementById('loading-tip').innerText = '正在加载第4块...';
        const c3 = await fetch('poetry_db_3.json').then(r => r.json());
        document.getElementById('loading-tip').innerText = '正在加载第5块...';
        const c4 = await fetch('poetry_db_4.json').then(r => r.json());
        
        const authorCSV = await fetch('ci_author_topK.csv').then(r => r.text());
        const rhythmicCSV = await fetch('ci_rhythmic_topK.csv').then(r => r.text());
        authorHeatMap = parseCSV(authorCSV);
        rhythmicHeatMap = parseCSV(rhythmicCSV);
        
        db = { 
            authors: c0.authors, 
            rhythmics: c0.rhythmics, 
            author_heat: c0.author_heat || {},
            rhythmic_heat: c0.rhythmic_heat || {},
            poems: c0.poems.concat(c1.poems, c2.poems, c3.poems, c4.poems) 
        };
        
        db.authors.sort((a, b) => {
            const heatA = authorHeatMap[a] !== undefined ? authorHeatMap[a] : -1;
            const heatB = authorHeatMap[b] !== undefined ? authorHeatMap[b] : -1;
            return heatB - heatA;
        });
        
        db.rhythmics.sort((a, b) => {
            const heatA = rhythmicHeatMap[a] !== undefined ? rhythmicHeatMap[a] : -1;
            const heatB = rhythmicHeatMap[b] !== undefined ? rhythmicHeatMap[b] : -1;
            return heatB - heatA;
        });
        
        document.getElementById('loading-tip').innerText = '加载完成!';
    } catch (err) {
        console.error("加载失败:", err);
        document.getElementById('loading-tip').innerText = '加载失败: ' + err.message;
        setTimeout(() => { document.getElementById('loading-overlay').classList.add('opacity-0'); }, 3000);
        return;
    }
    setupSidebar();
    setupSearch();
document.getElementById('category-load-more-btn').onclick = () => {
    if (currentView === 'rhythmics') renderRhythmicsList();
    else if (currentView === 'authors' || currentView === 'authors2') renderAuthorsList();
};
    renderHome();
    setupInfiniteScroll();
    document.getElementById('loading-overlay').classList.add('opacity-0');
}

function setupSidebar() {
    document.querySelectorAll('.nav-item').forEach(item => {
        item.onclick = () => {
            document.querySelectorAll('.nav-item').forEach(i => i.classList.remove('active'));
            item.classList.add('active');
            const view = item.dataset.view;
            if (view === 'rhythmics') {
                hideHomeExtras();
                currentView = 'rhythmics';
                displayedCount = 0;
                catCount = 0;
                document.getElementById('content-grid').innerHTML = '';
                document.getElementById('category-chips').innerHTML = '';
                document.getElementById('category-load-more-container').classList.remove('hidden');
                document.getElementById('load-more-trigger').classList.add('hidden');
                document.getElementById('content-grid').classList.add('grid-cols-4-fixed');
                renderRhythmicsList();
            } else if (view === 'authors') {
                hideHomeExtras();
                currentView = 'authors';
                displayedCount = 0;
                catCount = 0;
                document.getElementById('content-grid').innerHTML = '';
                document.getElementById('category-chips').innerHTML = '';
                document.getElementById('category-load-more-container').classList.remove('hidden');
                document.getElementById('load-more-trigger').classList.add('hidden');
                document.getElementById('content-grid').classList.remove('grid-cols-4-fixed');
                renderAuthorsList();
            } else if (view === 'authors2') {
                hideHomeExtras();
                currentView = 'authors2';
                displayedCount = 0;
                catCount = 0;
                document.getElementById('content-grid').innerHTML = '';
                document.getElementById('category-chips').innerHTML = '';
                document.getElementById('category-load-more-container').classList.add('hidden');
                document.getElementById('load-more-trigger').classList.add('hidden');
                document.getElementById('content-grid').classList.remove('grid-cols-4-fixed');
                renderEightMasters();
            } else if (view === 'home') {
                currentView = 'home';
                displayedCount = 0;
                document.getElementById('content-grid').classList.remove('grid-cols-4-fixed');
                document.getElementById('category-load-more-container').classList.add('hidden');
                document.getElementById('load-more-trigger').classList.remove('hidden');
                renderHome();
            } else if (view === 'recent') {
                hideHomeExtras();
                currentView = 'recent';
                displayedCount = 0;
                document.getElementById('content-grid').classList.remove('grid-cols-4-fixed');
                document.getElementById('category-load-more-container').classList.add('hidden');
                document.getElementById('load-more-trigger').classList.add('hidden');
                filteredPoems = recentPoems;
                document.getElementById('content-grid').innerHTML = '';
                renderNextPage();
            }
        };
    });
}

function renderHome() {
    filteredPoems = [...db.poems].sort((a, b) => (b.rhythmic_heat || 0) - (a.rhythmic_heat || 0));
    document.getElementById('content-grid').classList.remove('grid-cols-4-fixed');
    document.getElementById('category-load-more-container').classList.add('hidden');
    document.getElementById('load-more-trigger').classList.remove('hidden');
    document.getElementById('category-chips').innerHTML = '';
    
    renderHero();
    renderFeaturedAuthors();
    document.getElementById('home-hero').classList.remove('hidden');
    document.getElementById('featured-authors').classList.remove('hidden');
    
    renderNextPage();
}

function renderHero() {
    const q = FAMOUS_QUOTES[Math.floor(Math.random() * FAMOUS_QUOTES.length)];
    const heroBg = document.getElementById('hero-bg');
    const heroQuote = document.getElementById('hero-quote');
    const heroAttr = document.getElementById('hero-attribution');
    heroQuote.innerText = `「${q.text}」`;
    heroAttr.innerText = `—— ${q.author}《${q.poem}》`;
    const imgIdx = Math.floor(Math.random() * 195) + 1;
    const imgNum = imgIdx.toString().padStart(4, '0');
    heroBg.style.backgroundImage = `url(${illustrationBase}other_${imgNum}.png)`;
    const clean = q.text.replace(/[，。！？、；：""''（）《》·]/g, '').substring(0, 6);
    currentHeroPoem = db.poems.find(p => p.author === q.author && p.paragraphs.some(l => l.includes(clean)))
        || db.poems.find(p => p.author === q.author && p.rhythmic.includes(q.poem.replace(/[·].*$/, '')));
    document.getElementById('hero-detail-btn').onclick = () => {
        if (!currentHeroPoem) return;
        const idx = db.poems.indexOf(currentHeroPoem);
        openDetail(currentHeroPoem, getImagePath(idx >= 0 ? idx : 0));
    };
}

function renderFeaturedAuthors() {
    const grid = document.getElementById('featured-authors-grid');
    grid.innerHTML = '';
    const names = FEATURED_AUTHORS.filter(name => db.poems.some(p => p.author === name));
    names.forEach(name => {
        const poems = db.poems.filter(p => p.author === name);
        const card = document.createElement('div');
        card.className = 'featured-author-card';
        const imgPath = getAuthorImagePath(name);
        card.innerHTML = `<div class="avatar"><span class="initial">${name[0]}</span><img src="${imgPath}" loading="lazy" onerror="if(!this.dataset.fallback){this.dataset.fallback='1';this.src='./other_images/人物肖像/空白.png'}"></div><div class="name">${name}</div><div class="count">${poems.length} 首</div>`;
        card.onclick = () => {
            filteredPoems = poems;
            currentView = 'filter';
            hideHomeExtras();
            document.getElementById('content-grid').innerHTML = '';
            document.getElementById('category-load-more-container').classList.add('hidden');
            document.getElementById('load-more-trigger').classList.remove('hidden');
            displayedCount = 0;
            renderNextPage();
        };
        grid.appendChild(card);
    });
}

function renderRhythmicsList() {
    const container = document.getElementById('content-grid');
    const start = catCount;
    const end = Math.min(start + CAT_PAGE_SIZE, db.rhythmics.length);
    for (let i = start; i < end; i++) {
        const name = db.rhythmics[i];
        const card = document.createElement('div');
        card.className = 'video-card group';
        const heat = rhythmicHeatMap[name] || 0;
        const poems = db.poems.filter(p => p.rhythmic === name);
        const imgUrl = getImagePath(i);
        card.innerHTML = '<div class="thumbnail shadow-sm"><img src="' + imgUrl + '" loading="lazy" onerror="this.style.display=\'none\'"></div><div class="mt-3 flex gap-3"><div class="w-9 h-9 rounded-full bg-[rgba(90,140,140,0.1)] text-[var(--ru-sky)] border border-[rgba(90,140,140,0.2)] shrink-0 flex items-center justify-center text-xs font-bold font-serif">词</div><div><h3 class="font-bold text-sm line-clamp-2 leading-snug group-hover:text-[var(--cinnabar)] transition-colors text-[var(--ink-dark)]">' + name + '</h3><p class="text-[var(--ink-muted)] text-xs mt-1">词作 ' + poems.length + ' 首</p><p class="text-[var(--ink-muted)] opacity-80 text-xs">热度 ' + heat + '</p></div></div>';
        card.onclick = () => {
            hideHomeExtras();
            filteredPoems = db.poems.filter(p => p.rhythmic === name);
            currentView = 'filter';
            document.getElementById('content-grid').innerHTML = '';
            document.getElementById('content-grid').classList.remove('grid-cols-4-fixed');
            document.getElementById('category-load-more-container').classList.add('hidden');
            document.getElementById('load-more-trigger').classList.remove('hidden');
            displayedCount = 0;
            renderNextPage();
        };
        container.appendChild(card);
    }
    catCount = end;
    document.getElementById('category-load-more-container').classList.toggle('hidden', catCount >= db.rhythmics.length);
}

function renderAuthorsList() {
    const container = document.getElementById('content-grid');
    const start = catCount;
    const end = Math.min(start + CAT_PAGE_SIZE, db.authors.length);
    for (let i = start; i < end; i++) {
        const name = db.authors[i];
        const card = document.createElement('div');
        card.className = 'video-card group';
        const authorImg = getAuthorImagePath(name);
        const poems = db.poems.filter(p => p.author === name);
        const totalHeat = authorHeatMap[name] || 0;
        card.innerHTML = '<div class="thumbnail shadow-sm"><img src="' + authorImg + '" loading="lazy" onerror="this.style.display=\'none\'; this.parentElement.innerHTML=\'<div class=\\\'w-full h-full flex items-center justify-center text-4xl font-bold font-serif text-[var(--ru-sky)] bg-[rgba(90,140,140,0.05)]\\\'>' + name[0] + '</div>\';"></div><div class="mt-3 flex gap-3"><div class="w-9 h-9 rounded-full bg-[rgba(90,140,140,0.1)] text-[var(--ru-sky)] border border-[rgba(90,140,140,0.2)] shrink-0 flex items-center justify-center text-xs font-bold font-serif">' + name[0] + '</div><div><h3 class="font-bold text-sm line-clamp-2 leading-snug group-hover:text-[var(--cinnabar)] transition-colors text-[var(--ink-dark)]">' + name + '</h3><p class="text-[var(--ink-muted)] text-xs mt-1">词作 ' + poems.length + ' 首</p><p class="text-[var(--ink-muted)] opacity-80 text-xs">热度 ' + totalHeat + '</p></div></div>';
        card.onclick = () => {
            hideHomeExtras();
            filteredPoems = poems;
            currentView = 'filter';
            document.getElementById('content-grid').innerHTML = '';
            document.getElementById('content-grid').classList.remove('grid-cols-4-fixed');
            document.getElementById('category-load-more-container').classList.add('hidden');
            document.getElementById('load-more-trigger').classList.remove('hidden');
            displayedCount = 0;
            renderNextPage();
        };
        container.appendChild(card);
    }
    catCount = end;
    document.getElementById('category-load-more-container').classList.toggle('hidden', catCount >= db.authors.length);
}

function renderEightMasters() {
    const container = document.getElementById('content-grid');
    container.innerHTML = '';
    EIGHT_MASTERS.forEach((name, idx) => {
        const poems = db.poems.filter(p => p.author === name);
        const card = document.createElement('div');
        card.className = 'video-card group';
        const authorImg = getAuthorImagePath(name);
        const heat = authorHeatMap[name] || 0;
        card.innerHTML = '<div class="thumbnail shadow-sm"><img src="' + authorImg + '" loading="lazy" onerror="this.style.display=\'none\'; this.parentElement.innerHTML=\'<div class=\\\'w-full h-full flex items-center justify-center text-4xl font-bold font-serif text-[var(--ru-sky)] bg-[rgba(90,140,140,0.05)]\\\'>' + name[0] + '</div>\';"></div><div class="mt-3 flex gap-3"><div class="w-9 h-9 rounded-full bg-[rgba(90,140,140,0.1)] text-[var(--ru-sky)] border border-[rgba(90,140,140,0.2)] shrink-0 flex items-center justify-center text-xs font-bold font-serif">' + name[0] + '</div><div><h3 class="font-bold text-sm line-clamp-2 leading-snug group-hover:text-[var(--cinnabar)] transition-colors text-[var(--ink-dark)]">' + name + '</h3><p class="text-[var(--ink-muted)] text-xs mt-1">词作 ' + poems.length + ' 首</p><p class="text-[var(--ink-muted)] opacity-80 text-xs">热度 ' + heat + '</p></div></div>';
        if (poems.length > 0) {
            card.onclick = () => {
                hideHomeExtras();
                filteredPoems = poems;
                currentView = 'filter';
                document.getElementById('content-grid').innerHTML = '';
                document.getElementById('content-grid').classList.remove('grid-cols-4-fixed');
                document.getElementById('category-load-more-container').classList.add('hidden');
                document.getElementById('load-more-trigger').classList.remove('hidden');
                displayedCount = 0;
                renderNextPage();
            };
        }
        container.appendChild(card);
    });
}

function renderNextPage() {
    const container = document.getElementById('content-grid');
    const start = displayedCount;
    const end = Math.min(start + PAGE_SIZE, filteredPoems.length);
    if (start >= filteredPoems.length) {
        document.getElementById('no-more-msg').classList.remove('hidden');
        return;
    }
    document.getElementById('no-more-msg').classList.add('hidden');
    if (start === 0) {
        container.classList.remove('card-stagger');
        void container.offsetWidth;
        container.classList.add('card-stagger');
    }
    const fragment = document.createDocumentFragment();
    for (let i = start; i < end; i++) {
        const poem = filteredPoems[i];
        const card = createVideoCard(poem, i);
        fragment.appendChild(card);
    }
    container.appendChild(fragment);
    displayedCount = end;
    if (displayedCount < filteredPoems.length) {
        document.getElementById('load-more-trigger').style.opacity = '1';
    }
}

function createVideoCard(poem, index) {
    const div = document.createElement('div');
    div.className = 'video-card group';
    const imgUrl = getImagePath(index);
    const authorImg = getAuthorImagePath(poem.author);
    div.innerHTML = '<div class="thumbnail shadow-sm"><img src="' + imgUrl + '" loading="lazy" onerror="this.style.display=\'none\'"></div><div class="mt-3 flex gap-3"><div class="w-9 h-9 rounded-full bg-[rgba(90,140,140,0.05)] border border-[rgba(90,140,140,0.25)] text-[var(--ru-sky)] shrink-0 flex items-center justify-center text-xs font-bold font-serif overflow-hidden"><img src="' + authorImg + '" class="w-full h-full object-cover mix-blend-mode-multiply" onerror="this.style.display=\'none\'; this.parentElement.innerText=\'' + poem.author[0] + '\';"></div><div><h3 class="font-bold text-sm line-clamp-2 leading-snug group-hover:text-[var(--cinnabar)] transition-colors text-[var(--ink-dark)]">' + poem.rhythmic + '</h3><p class="text-[var(--ink-muted)] text-xs mt-1 hover:text-[var(--ru-sky)] transition-colors">' + poem.author + '</p><p class="text-[var(--ink-muted)] opacity-80 text-xs">推荐 • 热度 ' + (poem.rhythmic_heat || 0) + '</p></div></div>';
    div.onclick = () => openDetail(poem, imgUrl);
    return div;
}

function openDetail(poem, imgUrl) {
    const overlay = document.getElementById('detail-overlay');
    document.getElementById('detail-bg').style.backgroundImage = 'url(' + imgUrl + ')';
    document.getElementById('poem-title').innerText = poem.rhythmic;
    document.getElementById('poem-author').innerText = poem.author;
    const pContainer = document.getElementById('poem-paragraphs');
    pContainer.innerHTML = '';
    poem.paragraphs.forEach((line, idx) => {
        const p = document.createElement('p');
        p.className = 'poem-line';
        p.innerText = line;
        pContainer.appendChild(p);
        // 在 1.0秒（卷轴展开大半后）开始自上而下逐行显现
        setTimeout(() => { p.classList.add('visible'); }, 1000 + idx * 400);
    });
    overlay.classList.add('active');
    overlay.classList.remove('hidden');
    addToRecent(poem);
}

function addToRecent(poem) {
    recentPoems = [poem, ...recentPoems.filter(p => p.paragraphs[0] !== poem.paragraphs[0])].slice(0, 50);
    localStorage.setItem('recent_poems', JSON.stringify(recentPoems));
}

document.getElementById('close-detail').onclick = () => {
    const overlay = document.getElementById('detail-overlay');
    overlay.classList.remove('active');
    setTimeout(() => overlay.classList.add('hidden'), 500);
};

function setupSearch() {
    const input = document.getElementById('search-input');
    const btn = document.getElementById('search-btn');
    function doSearch() {
        const val = input.value.trim().toLowerCase();
        if (!val) { renderHome(); return; }
        hideHomeExtras();
        filteredPoems = db.poems.filter(p => p.rhythmic.includes(val) || p.author.includes(val) || p.paragraphs.some(line => line.includes(val)));
        document.getElementById('content-grid').innerHTML = '';
        document.getElementById('category-chips').innerHTML = '';
        displayedCount = 0;
        renderNextPage();
    }
    input.onkeydown = (e) => { if (e.key === 'Enter') doSearch(); };
    btn.onclick = doSearch;
    input.oninput = (e) => {
        const val = e.target.value.trim().toLowerCase();
        if (!val) { renderHome(); return; }
        hideHomeExtras();
        filteredPoems = db.poems.filter(p => p.rhythmic.includes(val) || p.author.includes(val) || p.paragraphs.some(line => line.includes(val)));
        document.getElementById('content-grid').innerHTML = '';
        document.getElementById('category-chips').innerHTML = '';
        displayedCount = 0;
        renderNextPage();
    };
}

function setupInfiniteScroll() {
    const main = document.querySelector('main');
    let isThrottled = false;
    main.onscroll = () => {
        if (isThrottled) return;
        if (currentView === 'rhythmics' || currentView === 'authors' || currentView === 'authors2') return;
        if (displayedCount >= filteredPoems.length) return;
        if (main.scrollTop + main.clientHeight >= main.scrollHeight - LOAD_MORE_THRESHOLD) {
            isThrottled = true;
            document.getElementById('load-more-trigger').style.opacity = '0';
            setTimeout(() => { renderNextPage(); isThrottled = false; }, 150);
        }
    };
}

init();