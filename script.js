// Tab switching
const tabs = [
  {tab: 'tab-library', section: 'library-section'},
  {tab: 'tab-converter', section: 'converter-section'},
  {tab: 'tab-practice', section: 'practice-section'}
];
tabs.forEach((t, i) => {
  document.getElementById(t.tab).onclick = () => {
    tabs.forEach(tt => {
      document.getElementById(tt.tab).classList.remove('active');
      document.getElementById(tt.section).classList.add('hidden');
    });
    document.getElementById(t.tab).classList.add('active');
    document.getElementById(t.section).classList.remove('hidden');
  }
});

// Numeral System Library Entries
const systems = {
  roman: {
    name: 'Roman',
    info: `<b>Base</b>: 10<br>
  <b>Symbols</b>: I (1), V (5), X (10), L (50), C (100), D (500), M (1000)<br>
  <b>Logic</b>: Combine/add/subtract letters, e.g., IV=4, VI=6<br>
  <b>Context</b>: Ancient Rome, Europe` },
  chinese: {
    name: 'Chinese',
    info: `<b>Base</b>: 10<br>
  <b>Symbols</b>: 一(1), 二(2), 三(3), 十(10), 百(100), 千(1000)<br>
  <b>Logic</b>: Unit-structured counting, positional repeat<br>
  <b>Context</b>: China, oldest surviving decimal notation` },
  mayan: {
    name: 'Mayan',
    info: `<b>Base</b>: 20<br>
  <b>Symbols</b>: Dots (1), Bars (5), Shell (0)<br>
  <b>Logic</b>: Stacked-vigesimal, dots-bars<br>
  <b>Context</b>: Mesoamerica, calendar math`
  }
};

document.querySelectorAll('.system-btn').forEach(btn => {
  btn.onclick = () => {
    const sys = btn.getAttribute('data-system');
    document.getElementById('system-info').innerHTML = `<h3>${systems[sys].name}</h3>${systems[sys].info}`;
  }
});

// ---- Simple Converter Logic ----
function toRoman(num) {
  const map = [
    [1000, 'M'], [900, 'CM'], [500, 'D'], [400, 'CD'], [100,'C'],[90,'XC'],[50,'L'],[40,'XL'],[10,'X'],[9,'IX'],[5,'V'],[4,'IV'],[1,'I']
  ];
  let res = '';
  for (const [v, s] of map) {
    while(num >= v) { res += s; num -= v; }
  }
  return res;
}

function toChinese(num) {
  const digits = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九'];
  const units = ['', '十', '百', '千'];
  let str = '';
  num = String(num);
  for(let i = 0; i < num.length; i++) {
    let n = +num[num.length-1-i];
    if(n) str = digits[n] + units[i] + str;
  }
  return str || '零';
}

function toMayan(num) {
  if (num === 0) return '𝟘';
  let out = [];
  while (num > 0) {
    let d = num % 20;
    let shell = d === 0 ? '𝟘' : '';
    let bars = d >= 5 ? '—'.repeat(Math.floor(d/5)) : '';
    let dots = '.'.repeat(d%5);
    out.unshift(shell || bars + dots);
    num = Math.floor(num/20);
  }
  return out.join(' | ');
}

function fromRoman(str) {
  const map = {I:1,V:5,X:10,L:50,C:100,D:500,M:1000};
  let prev = 0, total = 0;
  str = str.toUpperCase();
  for(let i=str.length-1;i>=0;i--){
    let val = map[str[i]]||0;
    if(val<prev) total-=val; else total+=val;
    prev=val;
  }
  return total;
}
// Only demo: Chinese and Mayan reverse not implemented.

document.getElementById('converter-form').onsubmit = e => {
  e.preventDefault();
  let n = +document.getElementById('arabic-input').value;
  let sys = document.getElementById('convert-system').value;
  let output = '';
  if (sys === 'roman') output = toRoman(n);
  else if (sys === 'chinese') output = toChinese(n);
  else if (sys === 'mayan') output = toMayan(n);
  document.getElementById('converter-output').innerHTML = `<b>Result:</b> ${output}`;
};
