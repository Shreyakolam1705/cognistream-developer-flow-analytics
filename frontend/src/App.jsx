import { Card, Metric, Text, Grid, AreaChart, BarChart, Badge } from "@tremor/react";
import ContextSwitching from "./components/ContextSwitching";

const metrics = [
  { title: "Total Commits", value: "128", color: "blue", note: "+12% vs last week" },
  { title: "Hours in IDE", value: "46.5", color: "emerald", note: "+3.2 hrs" },
  { title: "Slack Interruptions", value: "73", color: "rose", note: "+9 alerts" },
  { title: "Flow Blocks (90+ min)", value: "9", color: "violet", note: "-2 blocks" },
];

const chartData = [
  { day: "Mon", Commits: 18, Interruptions: 12 },
  { day: "Tue", Commits: 25, Interruptions: 9 },
  { day: "Wed", Commits: 22, Interruptions: 15 },
  { day: "Thu", Commits: 30, Interruptions: 11 },
  { day: "Fri", Commits: 33, Interruptions: 26 },
];

const hoursData = [
  { day: "Mon", "Flow hours": 4.5, "Interrupted hours": 1.5 },
  { day: "Tue", "Flow hours": 5.2, "Interrupted hours": 1.1 },
  { day: "Wed", "Flow hours": 3.8, "Interrupted hours": 2.4 },
  { day: "Thu", "Flow hours": 5.6, "Interrupted hours": 1.3 },
  { day: "Fri", "Flow hours": 3.1, "Interrupted hours": 3.2 },
];

const lift =
  "rounded-xl shadow-xl hover:shadow-2xl hover:-translate-y-2 transition-all duration-300";

export default function App() {
  return (
    <main className="p-6 max-w-6xl mx-auto">
      <div className="rounded-2xl shadow-2xl bg-gradient-to-r from-blue-600 via-violet-600 to-rose-500 p-6 text-white">
        <h1 className="text-3xl font-bold">CogniStream: Developer Flow-State Dashboard</h1>
        <p className="mt-1 opacity-90">Mock data - Week 2 base metrics</p>
      </div>

      <Grid numItemsSm={2} numItemsLg={4} className="gap-6 mt-8">
        {metrics.map((item) => (
          <div key={item.title} className={lift}>
            <Card decoration="top" decorationColor={item.color}>
              <Text>{item.title}</Text>
              <Metric>{item.value}</Metric>
              <Badge className="mt-2" color={item.color}>
                {item.note}
              </Badge>
            </Card>
          </div>
        ))}
      </Grid>

      <Grid numItemsLg={2} className="gap-6 mt-8">
        <div className={lift}>
          <Card>
            <Text className="font-semibold text-lg">Commits vs Interruptions (mock)</Text>
            <AreaChart
              className="h-72 mt-4"
              data={chartData}
              index="day"
              categories={["Commits", "Interruptions"]}
              colors={["blue", "rose"]}
            />
          </Card>
        </div>
        <div className={lift}>
          <Card>
            <Text className="font-semibold text-lg">Flow hours vs Interrupted hours (mock)</Text>
            <BarChart
              className="h-72 mt-4"
              data={hoursData}
              index="day"
              categories={["Flow hours", "Interrupted hours"]}
              colors={["emerald", "amber"]}
            />
          </Card>
        </div>
      </Grid>
      <div className="mt-8"><ContextSwitching /></div>
    </main>
  );
}
