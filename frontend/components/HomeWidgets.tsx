import React from "react";

const HomeWidgets: React.FC = () => {
  return (
    <div className="grid grid-cols-3 gap-4">
      <section className="col-span-2 rounded border bg-gray-50 p-4">
        <h2 className="mb-2 text-sm font-semibold">My Tasks</h2>
        <div className="text-xs text-gray-600">Today: 0 • Upcoming: 0 • Overdue: 0</div>
      </section>
      <section className="rounded border bg-gray-50 p-4">
        <h2 className="mb-2 text-sm font-semibold">Recent Projects</h2>
        <div className="text-xs text-gray-600">No recent projects</div>
      </section>
    </div>
  );
};

export default HomeWidgets;

