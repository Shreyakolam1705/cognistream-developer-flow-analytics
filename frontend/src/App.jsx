import { Card, Metric, Text, Title, Grid, AreaChart } from "@tremor/react";

const metrics = [
  { title: "Total Commits", value: "128" },
  { title: "Hours in IDE", value: "46.5" },
  { title: "Slack Interruptions", value: "73" },
  { title: "Flow Blocks (90+ min)", value: "9" },
];

const chartData = [
  { day: "Mon", Commits: 18, Interruptions: 12 },
  { day: "Tue", Commits: 25, Interruptions: 9 },
  { day: "Wed", Commits: 22, Interruptions: 15 },
  { day: "Thu", Commits: 30, Interruptions: 11 },
  { day: "Fri", Commits: 33, Interruptions: 26 },
];

export default function App() {
  return (
    <main className="p-6 max-w-6xl mx-auto">
      <Title className="text-2xl">CogniStream: Developer Flow-State Dashboard</Title>
      <Text>Mock data - Week 1 scaffold</Text>

      <Grid numItemsSm={2} numItemsLg={4} className="gap-6 mt-6">
        {metrics.map((item) => (
          <Card key={item.title}>
            <Text>{item.title}</Text>
            <Metric>{item.value}</Metric>
          </Card>
        ))}
      </Grid>

      <Card className="mt-6">
        <Title>Commits vs Interruptions (mock)</Title>
        <AreaChart
          className="h-72 mt-4"
          data={chartData}
          index="day"
          categories={["Commits", "Interruptions"]}
          colors={["blue", "rose"]}
        />
      </Card>
    </main>
  );
}
