import { BarChart, Card, Title, Text } from "@tremor/react";

// Values copied from ClickHouse query results (mock data).
// Queries: sql/context_switches.sql and sql/flow_blocks.sql
const switchesByDeveloper = [
  { developer: "Kiran", Switches: 35 },
  { developer: "Asha", Switches: 32 },
  { developer: "Meera", Switches: 30 },
  { developer: "Ravi", Switches: 28 },
];

const switchesByHour = [
  { hour: "09:00", Switches: 10 },
  { hour: "10:00", Switches: 17 },
  { hour: "11:00", Switches: 14 },
  { hour: "12:00", Switches: 16 },
  { hour: "13:00", Switches: 10 },
  { hour: "14:00", Switches: 17 },
  { hour: "15:00", Switches: 11 },
  { hour: "16:00", Switches: 20 },
  { hour: "17:00", Switches: 10 },
];

const flowBlocksByDeveloper = [
  { developer: "Kiran", "Flow blocks": 4 },
  { developer: "Asha", "Flow blocks": 3 },
  { developer: "Ravi", "Flow blocks": 2 },
  { developer: "Meera", "Flow blocks": 1 },
];

export default function ContextSwitching() {
  return (
    <div className="space-y-6">
      <Card>
        <Title>Context switches by developer</Title>
        <Text>Slack events within 60 minutes after IDE activity</Text>
        <BarChart
          className="mt-4 h-72"
          data={switchesByDeveloper}
          index="developer"
          categories={["Switches"]}
          colors={["blue"]}
          yAxisWidth={40}
        />
      </Card>

      <Card>
        <Title>Context switches by hour</Title>
        <Text>Busiest hour: 16:00 with 20 switches</Text>
        <BarChart
          className="mt-4 h-72"
          data={switchesByHour}
          index="hour"
          categories={["Switches"]}
          colors={["amber"]}
          yAxisWidth={40}
        />
      </Card>

      <Card>
        <Title>Flow blocks by developer</Title>
        <Text>90+ minutes, no Slack event, idle gaps of 60 minutes or less</Text>
        <BarChart
          className="mt-4 h-72"
          data={flowBlocksByDeveloper}
          index="developer"
          categories={["Flow blocks"]}
          colors={["emerald"]}
          yAxisWidth={40}
        />
      </Card>
    </div>
  );
}