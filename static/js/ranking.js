async function loadRanking() {
    const rankingArea = document.getElementById('rankingArea');

    try {
        // ランキングAPIからデータを取得
        const response = await fetch('/api/ranking');

        if (!response.ok) {
            throw new Error('ランキングの取得に失敗しました');
        }

        const rankings = await response.json();

        rankingArea.innerHTML = '';

        if (rankings.length === 0) {
            rankingArea.textContent = 'ユーザーが登録されていません。';
            return;
        }

        // テーブルを作成
        const table = document.createElement('table');

        const thead = document.createElement('thead');
        const headerRow = document.createElement('tr');

        ['順位', 'ユーザー名', '合計勉強時間'].forEach(text => {
            const th = document.createElement('th');
            th.textContent = text;
            headerRow.appendChild(th);
        });

        thead.appendChild(headerRow);
        table.appendChild(thead);

        // ランキングを表示
        const tbody = document.createElement('tbody');

        rankings.forEach((user, index) => {
            const row = document.createElement('tr');

            const rankCell = document.createElement('td');
            rankCell.textContent = `${index + 1}位`;

            const nameCell = document.createElement('td');
            nameCell.textContent = user.name;

            const timeCell = document.createElement('td');
            timeCell.textContent = `${user.total_minutes}分`;

            row.appendChild(rankCell);
            row.appendChild(nameCell);
            row.appendChild(timeCell);

            tbody.appendChild(row);
        });

        table.appendChild(tbody);
        rankingArea.appendChild(table);

    } catch (error) {
        console.error(error);
        rankingArea.textContent = 'ランキングを表示できませんでした。';
    }
}

// ページ読み込み時に実行
document.addEventListener('DOMContentLoaded', loadRanking);
