// Bar chart: Expenses per date
fetch('/data')
    .then(res => res.json())
    .then(data => {
        const labels = data.map(item => item[0]);
        const values = data.map(item => item[1]);

        new Chart(document.getElementById('dateChart'), {
            type: 'bar',
            data: {
                labels: labels,
                datasets: [{
                    label: 'Total Spent',
                    data: values,
                    backgroundColor: 'rgba(54, 162, 235, 0.6)'
                }]
            }
        });
    });

// Pie chart: Expenses per category
fetch('/category-data')
    .then(res => res.json())
    .then(data => {
        const labels = data.map(item => item[0]);
        const values = data.map(item => item[1]);

        new Chart(document.getElementById('categoryChart'), {
            type: 'pie',
            data: {
                labels: labels,
                datasets: [{
                    label: 'Spending by Category',
                    data: values,
                    backgroundColor: [
                        '#4dc9f6', '#f67019', '#f53794',
                        '#537bc4', '#acc236', '#166a8f'
                    ]
                }]
            }
        });
    });
