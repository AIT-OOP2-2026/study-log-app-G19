// 科目ごとの学習時間の割合（円グラフ）
let subjectChart = null;

// 科目の色（追加された順）：1番目は赤、2番目は青、…
const SUBJECT_COLORS = [
    '#e74c3c', // 赤
    '#3498db', // 青
    '#2ecc71', // 緑
    '#f1c40f', // 黄
    '#9b59b6', // 紫
    '#e67e22', // オレンジ
    '#1abc9c', // 水色
    '#95a5a6', // 灰色
];

async function loadSubjectChart(userId) {
    // ユーザーが選ばれていれば、user_id を付けてデータを取りに行く
    const url = userId ? `/api/subject-totals?user_id=${userId}` : '/api/subject-totals';
    const response = await fetch(url);
    const data = await response.json();

    // 科目が全体で何番目かで色を決める（色が足りなければ最初に戻る）
    const colors = data.color_indexes.map(i => SUBJECT_COLORS[i % SUBJECT_COLORS.length]);

    // 前のグラフがあれば消してから描き直す
    if (subjectChart) {
        subjectChart.destroy();
    }

    subjectChart = new Chart(document.getElementById('subjectChart'), {
        type: 'pie',
        data: {
            labels: data.labels,
            datasets: [{
                label: '学習時間（分）',
                data: data.totals,
                backgroundColor: colors,
            }]
        }
    });
}

// プルダウンでユーザーが変わったら描き直す
document.getElementById('userSelect').addEventListener('change', (e) => {
    loadSubjectChart(e.target.value);
});

// ページを開いたときは「全員」で表示する
loadSubjectChart('');