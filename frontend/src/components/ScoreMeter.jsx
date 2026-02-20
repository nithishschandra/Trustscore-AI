import React from 'react'

const ScoreMeter = ({ score, grade, riskLevel }) => {
  const percentage = Math.round(score * 100)
  const circumference = 2 * Math.PI * 70
  const strokeDashoffset = circumference - (percentage / 100) * circumference

  const getColor = () => {
    if (score >= 0.8) return '#10b981' // green
    if (score >= 0.6) return '#f59e0b' // yellow
    return '#ef4444' // red
  }

  const getRiskColor = () => {
    if (riskLevel === 'Low') return 'bg-green-100 text-green-800'
    if (riskLevel === 'Medium') return 'bg-yellow-100 text-yellow-800'
    return 'bg-red-100 text-red-800'
  }

  return (
    <div className="flex flex-col items-center">
      <div className="relative w-48 h-48">
        <svg className="transform -rotate-90 w-48 h-48">
          <circle
            cx="96"
            cy="96"
            r="70"
            stroke="#e5e7eb"
            strokeWidth="12"
            fill="none"
          />
          <circle
            cx="96"
            cy="96"
            r="70"
            stroke={getColor()}
            strokeWidth="12"
            fill="none"
            strokeDasharray={circumference}
            strokeDashoffset={strokeDashoffset}
            strokeLinecap="round"
            className="transition-all duration-1000 ease-out"
          />
        </svg>
        <div className="absolute inset-0 flex flex-col items-center justify-center">
          <span className="text-4xl font-bold" style={{ color: getColor() }}>
            {percentage}%
          </span>
          <span className="text-2xl font-semibold text-gray-700">{grade}</span>
        </div>
      </div>
      <div className={`mt-4 px-4 py-2 rounded-full font-semibold ${getRiskColor()}`}>
        Risk: {riskLevel}
      </div>
    </div>
  )
}

export default ScoreMeter
