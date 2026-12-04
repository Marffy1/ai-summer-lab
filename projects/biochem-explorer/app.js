// ==================== 1. 细胞器科普数据（共 13 类） ====================
const ORGANELLE_DATA = {
  "cell-wall": {
    name: "细胞壁",
    en: "Cell Wall",
    badgeText: "🌿 植物细胞专属",
    badgeClass: "plant",
    desc: "包在植物细胞最外面的坚硬保护壳，主要由纤维素组成，帮植物挺直身体、不怕风吹雨打。",
    metaphor: "就像骑士身上厚实的「盔甲」，或者房子外面的「承重砖墙」，让大树不用长骨头也能站得笔直！",
    diff: "植物细胞有细胞壁，所以看起来方方正正；动物细胞没有细胞壁，所以身体柔软、方便奔跑活动。"
  },
  "cell-membrane": {
    name: "细胞膜",
    en: "Cell Membrane",
    badgeText: "🤝 植物 & 动物共有",
    badgeClass: "shared",
    desc: "一层非常薄又有弹性的「门禁薄膜」，专门控制哪些营养可以进来、哪些废物必须排出去。",
    metaphor: "就像游乐园门口超尽责的「智能检票保安」，只放有用的氧气和养分进门，把有害物质拦在外面。",
    diff: "动植物细胞都有细胞膜！不过植物细胞膜躲在细胞壁里面，而动物细胞膜就是最外层的边界。"
  },
  "cytoplasm": {
    name: "细胞质",
    en: "Cytoplasm",
    badgeText: "🤝 植物 & 动物共有",
    badgeClass: "shared",
    desc: "充满在细胞内部的透明胶状液体，所有细胞器都漂浮在这里面，很多化学反应也在这里发生。",
    metaphor: "就像装满果肉的「果冻底料」，把细胞核、线粒体这些小伙伴稳稳托住，不让它们撞来撞去。",
    diff: "动植物细胞都离不开细胞质，它是细胞里最热闹的「生命活动大广场」。"
  },
  "nucleus": {
    name: "细胞核",
    en: "Nucleus",
    badgeText: "🤝 植物 & 动物共有",
    badgeClass: "shared",
    desc: "细胞里的最高指挥官，里面保存着珍贵的遗传密码 DNA，决定了你是长成大熊猫还是向日葵。",
    metaphor: "就像火箭发射中心的「总控大脑」，每天发号施令，安排细胞什么时候长大、什么时候分裂。",
    diff: "动植物都有细胞核。动物细胞的核常在正中间；成熟植物细胞的核常被大液泡挤到一边。"
  },
  "er": {
    name: "内质网",
    en: "Endoplasmic Reticulum (ER)",
    badgeText: "🤝 植物 & 动物共有",
    badgeClass: "shared",
    desc: "紧挨着细胞核的一片折叠膜管道，负责帮细胞加工蛋白质、合成脂质，并把物资运送到各个角落。",
    metaphor: "就像紧挨着总控室的「立体流水线 + 高速公路」，一边加工零件，一边把货物快速运走！",
    diff: "动植物细胞都有内质网，而且通常都像丝带一样紧紧围在细胞核旁边，方便第一时间接收指令。"
  },
  "ribosome": {
    name: "核糖体",
    en: "Ribosome",
    badgeText: "🤝 植物 & 动物共有",
    badgeClass: "shared",
    desc: "细胞里最小巧却超关键的「蛋白质制造机」，按照细胞核发来的设计图，把氨基酸拼装成各种蛋白质。",
    metaphor: "就像一台台微型「3D 打印机」，皮肤、肌肉、头发和植物生长需要的蛋白质，全靠它们拼出来！",
    diff: "不仅动植物细胞都有核糖体，连细菌里也有它——只要是活细胞，就离不开这台迷你打印机。"
  },
  "golgi": {
    name: "高尔基体",
    en: "Golgi Apparatus",
    badgeText: "🤝 植物 & 动物共有",
    badgeClass: "shared",
    desc: "由一叠弯弯的扁平囊组成的分拣中心，专门接收内质网送来的蛋白质，贴好标签、打包成小囊泡再寄出去。",
    metaphor: "就像细胞里的「智能快递中转站」，负责精包装、贴地址单，确保每个包裹准时送到目的地！",
    diff: "动植物都有高尔基体；在植物细胞分裂时，高尔基体还要额外帮忙修建新的细胞壁！"
  },
  "mitochondria": {
    name: "线粒体",
    en: "Mitochondria",
    badgeText: "🤝 植物 & 动物共有",
    badgeClass: "shared",
    desc: "负责把食物里的营养转化成细胞能直接使用的能量（ATP），是维持生命不停运转的动力源。",
    metaphor: "就像 24 小时发电的「微型电池充电站」，你跑步、思考、眨眼睛全靠它源源不断供电！",
    diff: "动植物细胞都有线粒体！动物因为经常奔跑运动，肌肉细胞里的线粒体往往特别多。"
  },
  "chloroplast": {
    name: "叶绿体",
    en: "Chloroplast",
    badgeText: "🌿 植物专属（绿色部位）",
    badgeClass: "plant",
    desc: "含有叶绿素的绿色小工厂，能吸收太阳光，把二氧化碳和水变成植物自己的食物（葡萄糖），顺便放出氧气。",
    metaphor: "就像自带太阳能板的「魔法零食厨房」，晒晒太阳就能自己做饭，难怪植物不用点外卖！",
    diff: "动物细胞没有叶绿体；注意植物也只有叶片、嫩茎等见光绿色部位有，埋在土里的根细胞通常也没有哦！"
  },
  "central-vacuole": {
    name: "中央大液泡",
    en: "Central Vacuole",
    badgeText: "🌿 成熟植物专属",
    badgeClass: "plant",
    desc: "植物细胞里超大的蓄水袋，里面装着水分、糖分和色素。喝饱水时会把细胞撑得鼓鼓的。",
    metaphor: "就像一个「巨无霸水球仓库」，西瓜之所以甜滋滋、咬起来脆脆的，全靠大液泡装满果汁！",
    diff: "成熟植物细胞通常有一个巨大的中央液泡；动物细胞绝不会有占满大半个房间的大液泡。"
  },
  "small-vacuole": {
    name: "小液泡（虚线：部分动物细胞有）",
    en: "Small Vacuole",
    badgeText: "◌ 部分动物有 / 非标配",
    badgeClass: "conditional",
    desc: "部分动物细胞中体积很小、数量不固定的小气泡，用来临时存放水分、养分或打包废物。",
    metaphor: "就像随身携带的「迷你收纳袋」，需要时才临时掏出来用，不像植物那样自带巨型水箱。",
    diff: "为什么画成虚线？因为并非所有动物细胞都有明显液泡，很多动物细胞里几乎看不到，草履虫等单细胞动物则较明显。"
  },
  "centrosome": {
    name: "中心体（植物侧虚线：仅低等植物有）",
    en: "Centrosome",
    badgeText: "◌ 动物标配 / 低等植物特有",
    badgeClass: "conditional",
    desc: "由两个互相垂直的小圆筒（中心粒）组成，细胞分裂时会拉出丝线，把染色体整齐分给两个新细胞。",
    metaphor: "就像细胞搬家时的「起重机牵引组」，拉紧绳索把遗传资料公平地一分为二，绝不偏心！",
    diff: "动物细胞普遍有中心体（实线）；植物中只有藻类、苔藓等低等植物有，大树花草等高等植物通常没有，所以植物侧画成虚线！"
  },
  "lysosome": {
    name: "溶酶体（植物侧虚线：存在学术分歧）",
    en: "Lysosome",
    badgeText: "◌ 动物标配 / 植物有分歧",
    badgeClass: "conditional",
    desc: "装满强力消化酶的小圆球，专门分解老化报废的细胞零件，还能消灭溜进来的细菌和病毒。",
    metaphor: "就像细胞里的「环保垃圾回收站 + 清洁卫士」，把废品拆成小零件重新利用，顺手清理入侵者！",
    diff: "动物细胞普遍有溶酶体（实线）；植物细胞中是否存在典型溶酶体一直有学术分歧，因为植物的大液泡通常已经兼职了消化清理工作，所以植物侧用虚线表示！"
  }
};

// ==================== 2. 趣味情景题库（共 7 题，每次随机抽 3 题） ====================
const QUIZ_BANK = [
  {
    scenario: "🧪 场景 1：显微镜侦探",
    question: "你在显微镜下发现一个方方正正的细胞，里面还有好多绿色小椭圆，它最可能是谁？",
    options: ["小狗的皮肤细胞", "菠菜叶片的植物细胞", "人类红细胞"],
    answerIndex: 1,
    explanation: "方正外形来自「细胞壁 (Cell Wall)」，绿色小椭圆是「叶绿体 (Chloroplast)」，这两样都是植物细胞的标志！"
  },
  {
    scenario: "🍉 场景 2：咬一口冰西瓜",
    question: "切开西瓜时流出又甜又多的西瓜汁，这些果汁原本主要藏在植物细胞的哪个结构里？",
    options: ["细胞核 (Nucleus)", "中央大液泡 (Central Vacuole)", "线粒体 (Mitochondria)"],
    answerIndex: 1,
    explanation: "植物细胞的「中央大液泡」就像超大果汁水库，里面储存了大量水分、糖分和天然色素。"
  },
  {
    scenario: "☀️ 场景 3：晒太阳就能吃饱？",
    question: "为什么路边的大树晒晒太阳就能长大，而我们人类晒太阳却还是会饿肚子？",
    options: [
      "因为动物细胞没有叶绿体 (Chloroplast)",
      "因为动物细胞没有细胞膜 (Cell Membrane)",
      "因为动物细胞没有线粒体 (Mitochondria)"
    ],
    answerIndex: 0,
    explanation: "只有植物绿色部位的细胞拥有「叶绿体」，能把阳光变成食物；动物没有叶绿体，只能靠吃饭获取营养。"
  },
  {
    scenario: "🖨️ 场景 4：蛋白质 3D 打印机",
    question: "无论植物长叶子还是动物长肌肉，都需要大量合成蛋白质，这项工作主要由哪个迷你细胞器完成？",
    options: ["核糖体 (Ribosome)", "细胞壁 (Cell Wall)", "中央大液泡 (Central Vacuole)"],
    answerIndex: 0,
    explanation: "「核糖体」是动植物共有的蛋白质制造机，就像微型 3D 打印机一样拼装蛋白质！"
  },
  {
    scenario: "📦 场景 5：细胞里的快递中转站",
    question: "内质网加工好的蛋白质，需要送给谁来「贴标签、精包装」再发往细胞各处？",
    options: ["高尔基体 (Golgi Apparatus)", "叶绿体 (Chloroplast)", "中心体 (Centrosome)"],
    answerIndex: 0,
    explanation: "「高尔基体」就像智能快递中转站，负责对蛋白质进行分类、包装和派送。"
  },
  {
    scenario: "🔍 场景 6：为什么植物侧画了虚线？",
    question: "在我们的细胞图里，植物细胞的「中心体」画成了虚线半透明，这是因为什么？",
    options: [
      "因为所有植物都没有中心体",
      "因为只有藻类、苔藓等低等植物有，高等植物通常没有",
      "因为中心体只在晚上出现"
    ],
    answerIndex: 1,
    explanation: "动物细胞普遍有中心体，而植物里只有低等植物才有，高等植物一般没有，因此用虚线提醒大家注意这个区别！"
  },
  {
    scenario: "♻️ 场景 7：细胞的垃圾回收站",
    question: "动物细胞靠「溶酶体」分解废物和入侵细菌，而在植物细胞里，这个清理工作通常由谁来兼职？",
    options: ["中央大液泡 (Central Vacuole)", "细胞壁 (Cell Wall)", "核糖体 (Ribosome)"],
    answerIndex: 0,
    explanation: "植物细胞是否存在独立溶酶体在学术上存在分歧，通常认为「中央大液泡」兼职了消化和回收废物的任务！"
  }
];

// ==================== 3. DOM 元素与状态管理 ====================
const exploreView = document.getElementById("explore-view");
const quizView = document.getElementById("quiz-view");
const btnExplore = document.getElementById("btn-explore");
const btnQuiz = document.getElementById("btn-quiz");

const organelles = document.querySelectorAll(".organelle");
const exploreProgress = document.getElementById("explore-progress");
const infoPlaceholder = document.getElementById("info-placeholder");
const infoContent = document.getElementById("info-content");
const infoBadge = document.getElementById("info-badge");
const infoTitle = document.getElementById("info-title");
const infoEn = document.getElementById("info-en");
const infoDesc = document.getElementById("info-desc");
const infoMetaphor = document.getElementById("info-metaphor");
const infoDiff = document.getElementById("info-diff");
const btnSpeak = document.getElementById("btn-speak");

const quizProgress = document.getElementById("quiz-progress");
const quizScore = document.getElementById("quiz-score");
const quizBody = document.getElementById("quiz-body");
const quizScenario = document.getElementById("quiz-scenario");
const quizQuestion = document.getElementById("quiz-question");
const quizOptions = document.getElementById("quiz-options");
const quizFeedback = document.getElementById("quiz-feedback");
const feedbackTitle = document.getElementById("feedback-title");
const feedbackText = document.getElementById("feedback-text");
const btnNextQuestion = document.getElementById("btn-next-question");
const quizResult = document.getElementById("quiz-result");
const resultEmoji = document.getElementById("result-emoji");
const resultTitle = document.getElementById("result-title");
const resultScoreText = document.getElementById("result-score-text");
const resultComment = document.getElementById("result-comment");
const btnRestartQuiz = document.getElementById("btn-restart-quiz");
const btnBackExplore = document.getElementById("btn-back-explore");

const TOTAL_ORGANELLES = Object.keys(ORGANELLE_DATA).length;
const exploredSet = new Set();
let currentOrganelleKey = null;

const QUIZ_ROUND_SIZE = 3;
const POINTS_PER_QUESTION = 10;
let quizState = {
  questions: [],
  currentIndex: 0,
  score: 0,
  answered: false
};

// ==================== 4. 探索模式交互 ====================
function selectOrganelle(partKey) {
  const data = ORGANELLE_DATA[partKey];
  if (!data) return;

  currentOrganelleKey = partKey;
  stopSpeech();

  // 双侧联动高亮：点击共有或对应细胞器时，植物与动物两侧同步点亮
  organelles.forEach((el) => {
    const isMatch = el.dataset.organelle === partKey;
    el.classList.toggle("selected", isMatch);
  });

  exploredSet.add(partKey);
  exploreProgress.textContent = `已探索 ${exploredSet.size} / ${TOTAL_ORGANELLES}`;

  // 渲染右侧科普卡片
  infoPlaceholder.classList.add("hidden");
  infoContent.classList.remove("hidden");
  infoContent.style.animation = "none";
  void infoContent.offsetWidth;
  infoContent.style.animation = "";

  infoBadge.textContent = data.badgeText;
  infoBadge.className = `badge ${data.badgeClass}`;
  infoTitle.textContent = data.name;
  infoEn.textContent = data.en;
  infoDesc.textContent = data.desc;
  infoMetaphor.textContent = data.metaphor;
  infoDiff.textContent = data.diff;
}

function stopSpeech() {
  if ("speechSynthesis" in window) {
    window.speechSynthesis.cancel();
  }
}

function speakCurrentOrganelle() {
  if (!currentOrganelleKey) return;
  if (!("speechSynthesis" in window)) {
    alert("当前浏览器暂不支持语音朗读功能。");
    return;
  }
  const data = ORGANELLE_DATA[currentOrganelleKey];
  stopSpeech();
  const text = `${data.name}，英文叫 ${data.en}。${data.desc}${data.metaphor}`;
  const utterance = new SpeechSynthesisUtterance(text);
  utterance.lang = "zh-CN";
  utterance.rate = 1.0;
  window.speechSynthesis.speak(utterance);
}

organelles.forEach((el) => {
  el.addEventListener("click", (event) => {
    event.stopPropagation();
    selectOrganelle(el.dataset.organelle);
  });

  el.addEventListener("keydown", (event) => {
    if (event.key === "Enter" || event.key === " ") {
      event.preventDefault();
      selectOrganelle(el.dataset.organelle);
    }
  });
});

btnSpeak.addEventListener("click", speakCurrentOrganelle);

// ==================== 5. 模式切换 ====================
function switchMode(mode) {
  stopSpeech();
  const isExplore = mode === "explore";

  exploreView.classList.toggle("hidden", !isExplore);
  quizView.classList.toggle("hidden", isExplore);

  btnExplore.classList.toggle("active", isExplore);
  btnExplore.setAttribute("aria-pressed", String(isExplore));

  btnQuiz.classList.toggle("active", !isExplore);
  btnQuiz.setAttribute("aria-pressed", String(!isExplore));

  if (!isExplore) {
    startQuiz();
  }
}

btnExplore.addEventListener("click", () => switchMode("explore"));
btnQuiz.addEventListener("click", () => switchMode("quiz"));
btnBackExplore.addEventListener("click", () => switchMode("explore"));

// ==================== 6. 挑战模式逻辑 ====================
function shuffleArray(list) {
  const arr = [...list];
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

function startQuiz() {
  quizState = {
    questions: shuffleArray(QUIZ_BANK).slice(0, QUIZ_ROUND_SIZE),
    currentIndex: 0,
    score: 0,
    answered: false
  };

  quizBody.classList.remove("hidden");
  quizResult.classList.add("hidden");
  renderQuestion();
}

function renderQuestion() {
  const currentQ = quizState.questions[quizState.currentIndex];
  quizState.answered = false;

  quizProgress.textContent = `第 ${quizState.currentIndex + 1} / ${QUIZ_ROUND_SIZE} 题`;
  quizScore.textContent = `当前得分：${quizState.score} 分`;
  quizScenario.textContent = currentQ.scenario;
  quizQuestion.textContent = currentQ.question;

  quizFeedback.classList.add("hidden");
  quizFeedback.classList.remove("is-correct", "is-wrong");

  quizOptions.innerHTML = "";
  const letters = ["A", "B", "C", "D"];

  currentQ.options.forEach((optText, idx) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "option-btn";
    btn.textContent = `${letters[idx]}. ${optText}`;
    btn.addEventListener("click", () => handleAnswer(idx, btn));
    quizOptions.appendChild(btn);
  });
}

function handleAnswer(selectedIndex, clickedBtn) {
  if (quizState.answered) return;
  quizState.answered = true;

  const currentQ = quizState.questions[quizState.currentIndex];
  const allButtons = quizOptions.querySelectorAll(".option-btn");
  const isCorrect = selectedIndex === currentQ.answerIndex;

  allButtons.forEach((btn, idx) => {
    btn.disabled = true;
    if (idx === currentQ.answerIndex) {
      btn.classList.add("correct");
    }
  });

  if (isCorrect) {
    quizState.score += POINTS_PER_QUESTION;
    quizScore.textContent = `当前得分：${quizState.score} 分`;
    quizFeedback.classList.add("is-correct");
    feedbackTitle.textContent = `🎉 答对啦！+${POINTS_PER_QUESTION} 分`;
  } else {
    clickedBtn.classList.add("wrong");
    quizFeedback.classList.add("is-wrong");
    feedbackTitle.textContent = "💡 差一点点！再看看解析：";
  }

  feedbackText.textContent = currentQ.explanation;
  btnNextQuestion.textContent =
    quizState.currentIndex === QUIZ_ROUND_SIZE - 1 ? "查看总成绩 🏆" : "下一题 →";
  quizFeedback.classList.remove("hidden");
}

function showQuizResult() {
  quizBody.classList.add("hidden");
  quizResult.classList.remove("hidden");

  const maxScore = QUIZ_ROUND_SIZE * POINTS_PER_QUESTION;
  resultScoreText.textContent = `总分：${quizState.score} / ${maxScore} 分`;

  if (quizState.score === maxScore) {
    resultEmoji.textContent = "🏆";
    resultTitle.textContent = "细胞探险大师！";
    resultComment.textContent = "全对通关！你已经彻底掌握植物细胞和动物细胞的核心区别啦！";
  } else if (quizState.score >= POINTS_PER_QUESTION * 2) {
    resultEmoji.textContent = "🌟";
    resultTitle.textContent = "细胞小达人！";
    resultComment.textContent = "表现超棒！再回顾一下刚才的小细节就能拿满分！";
  } else {
    resultEmoji.textContent = "🌱";
    resultTitle.textContent = "见习生物学家！";
    resultComment.textContent = "别灰心，回到探索模式多点几个细胞器，再来轻松反杀！";
  }
}

btnNextQuestion.addEventListener("click", () => {
  if (quizState.currentIndex < QUIZ_ROUND_SIZE - 1) {
    quizState.currentIndex += 1;
    renderQuestion();
  } else {
    showQuizResult();
  }
});

btnRestartQuiz.addEventListener("click", startQuiz);