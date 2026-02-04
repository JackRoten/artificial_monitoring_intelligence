// iOS App - Data Collection Service
class UsageDataCollector {
    func collectDailyData() -> UsageSnapshot {
        // Screen Time API data
        let screenTimeData = fetchScreenTimeData()
        
        // Context enrichment
        let context = ContextBuilder()
            .withCalendarEvents()
            .withHealthData() // sleep, activity
            .withLocation() // home/work/other
            .withManualLogs() // user reflections
            .build()
        
        return UsageSnapshot(
            apps: screenTimeData,
            context: context,
            timestamp: Date()
        )
    }
    
    func detectPatterns() -> [Pattern] {
        // Local pattern detection before sending to backend
        // Reduces data transmission, privacy-preserving
        return [
            detectAppSwitchingPattern(),
            detectLateNightUsage(),
            detectStressResponsePattern()
        ]
    }
}