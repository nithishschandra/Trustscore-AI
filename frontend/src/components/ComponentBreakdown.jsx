import React from 'react'

const ComponentBreakdown = ({ components }) => {
  const componentData = [
    {
      name: 'Profile Authenticity',
      key: 'profile_authenticity',
      weight: 30,
      icon: '👤'
    },
    {
      name: 'Skill Consistency',
      key: 'skill_consistency',
      weight: 25,
      icon: '🎯'
    },
    {
      name: 'Content Quality',
      key: 'content_quality',
      weight: 20,
      icon: '📝'
    },
    {
      name: 'AI Risk',
      key: 'ai_risk',
      weight: 15,
      icon: '🤖'
    },
    {
      name: 'Behavioral Patterns',
      key: 'behavioral_patterns',
      weight: 10,
      icon: '📊'
    }
  ]

  const getScoreColor = (score) => {
    if (score >= 0.8) return 'bg-green-500'
    if (score >= 0.6) return 'bg-yellow-500'
    return 'bg-red-500'
  }

  return (
    <div className="space-y-4">
      {componentData.map((comp) => {
        const data = components[comp.key]
        if (!data) return null

        const score = data.score
        const percentage = Math.round(score * 100)

        return (
          <div key={comp.key} className="bg-white p-4 rounded-lg shadow">
            <div className="flex items-center justify-between mb-2">
              <div className="flex items-center gap-2">
                <span className="text-2xl">{comp.icon}</span>
                <div>
                  <h3 className="font-semibold text-gray-800">{comp.name}</h3>
                  <span className="text-sm text-gray-500">Weight: {comp.weight}%</span>
                </div>
              </div>
              <div className="text-right">
                <div className="text-2xl font-bold text-gray-800">{percentage}%</div>
                <div className="text-xs text-gray-500">
                  Contribution: {(data.contribution * 100).toFixed(1)}%
                </div>
              </div>
            </div>
            <div className="w-full bg-gray-200 rounded-full h-3">
              <div
                className={`h-3 rounded-full transition-all duration-500 ${getScoreColor(score)}`}
                style={{ width: `${percentage}%` }}
              />
            </div>
          </div>
        )
      })}
    </div>
  )
}

export default ComponentBreakdown
