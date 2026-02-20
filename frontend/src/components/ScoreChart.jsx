import { Line } from 'react-chartjs-2'
import { Chart as ChartJS, CategoryScale, LinearScale, PointElement, LineElement, Title, Tooltip, Legend } from 'chart.js'

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, Title, Tooltip, Legend)

function ScoreChart({ data }) {
  const chartData = {
    labels: data.labels || [],
    datasets: [{
      label: 'Trust Score',
      data: data.scores || [],
      borderColor: 'rgb(59, 130, 246)',
      backgroundColor: 'rgba(59, 130, 246, 0.5)',
    }]
  }

  return (
    <div className="bg-white p-6 rounded shadow">
      <Line data={chartData} />
    </div>
  )
}

export default ScoreChart
