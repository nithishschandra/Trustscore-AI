import React from 'react'
import { Radar } from 'react-chartjs-2'
import {
  Chart as ChartJS,
  RadialLinearScale,
  PointElement,
  LineElement,
  Filler,
  Tooltip,
  Legend
} from 'chart.js'

ChartJS.register(RadialLinearScale, PointElement, LineElement, Filler, Tooltip, Legend)

const RadarChart = ({ components }) => {
  const labels = [
    'Profile Authenticity',
    'Skill Consistency',
    'Content Quality',
    'AI Risk',
    'Behavioral Patterns'
  ]

  const scores = [
    components.profile_authenticity?.score || 0,
    components.skill_consistency?.score || 0,
    components.content_quality?.score || 0,
    components.ai_risk?.score || 0,
    components.behavioral_patterns?.score || 0
  ]

  const data = {
    labels,
    datasets: [
      {
        label: 'Score',
        data: scores,
        backgroundColor: 'rgba(59, 130, 246, 0.2)',
        borderColor: 'rgba(59, 130, 246, 1)',
        borderWidth: 2,
        pointBackgroundColor: 'rgba(59, 130, 246, 1)',
        pointBorderColor: '#fff',
        pointHoverBackgroundColor: '#fff',
        pointHoverBorderColor: 'rgba(59, 130, 246, 1)'
      }
    ]
  }

  const options = {
    scales: {
      r: {
        beginAtZero: true,
        max: 1,
        ticks: {
          stepSize: 0.2
        }
      }
    },
    plugins: {
      legend: {
        display: false
      }
    }
  }

  return (
    <div className="w-full h-80">
      <Radar data={data} options={options} />
    </div>
  )
}

export default RadarChart
