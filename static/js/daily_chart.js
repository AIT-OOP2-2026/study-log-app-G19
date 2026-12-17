// 日毎の勉強時間グラフ（折れ線）
(function () {
    const select = document.getElementById('userSelect');
    const canvas = document.getElementById('dailyChart');

    // 最初は空のグラフを作っておき、データが届いたら中身だけ差し替える
    const chart = new Chart(canvas, {
        type: 'bar',
        data: {
            labels: [],
            datasets: [{
                label: '勉強時間（分）',
                data: [],
                borderColor: 'rgb(54, 162, 235)',
                backgroundColor: 'rgba(54, 162, 235, 0.2)',
                // tension: 0.2
            }]
        },
        options: {
            scales: {
                y: { beginAtZero: true, title: { display: true, text: '分' } }
            }
        }
    });

    // 選ばれているユーザーの日毎データを取得してグラフを更新する
    async function loadDaily() {
        const userId = select.value;  // 「全員」のときは空文字
        const url = userId ? `/api/daily?user_id=${userId}` : '/api/daily';
        try {
            const res = await fetch(url);
            const data = await res.json();
            chart.data.labels = data.labels;
            chart.data.datasets[0].data = data.minutes;
            chart.update();
        } catch (e) {
            console.error('日毎の勉強時間の取得に失敗しました', e);
        }
    }

    // プルダウンが変わったら再取得し、最初にも1回読み込む
    select.addEventListener('change', loadDaily);
    loadDaily();
})();