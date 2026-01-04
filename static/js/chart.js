function renderChart(calc, ml) {
  const ctx = document.getElementById('fuelChart').getContext('2d');
  new Chart(ctx, {
    type: 'bar',
    data: {
      labels: ['Calculated', 'ML Predicted'],
      datasets: [{
        label: 'Fuel (litres)',
        data: [calc, ml],
        borderWidth: 1
      }]
    },
    options: { scales: { y: { beginAtZero: true } } }
  });
}
