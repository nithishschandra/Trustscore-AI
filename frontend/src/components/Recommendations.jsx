import React from 'react'

const Recommendations = ({ recommendations }) => {
  if (!recommendations || recommendations.length === 0) return null

  return (
    <div className="bg-blue-50 border-l-4 border-blue-500 p-6 rounded-lg">
      <h3 className="text-lg font-semibold text-blue-900 mb-3 flex items-center gap-2">
        <span>💡</span>
        Recommendations
      </h3>
      <ul className="space-y-2">
        {recommendations.map((rec, index) => (
          <li key={index} className="flex items-start gap-2 text-blue-800">
            <span className="text-blue-500 mt-1">•</span>
            <span>{rec}</span>
          </li>
        ))}
      </ul>
    </div>
  )
}

export default Recommendations
