import React from "react";

const TaskList: React.FC = () => {
  const tasks = [
    { id: 1, name: "Sample Task", project: "Sample Project", due: "Today" },
  ];

  return (
    <div>
      <h1 className="mb-4 text-xl font-semibold">My Tasks</h1>
      <table className="min-w-full text-left text-sm">
        <thead>
          <tr className="border-b text-xs text-gray-500">
            <th className="py-2">Task</th>
            <th className="py-2">Project</th>
            <th className="py-2">Due</th>
          </tr>
        </thead>
        <tbody>
          {tasks.map((t) => (
            <tr key={t.id} className="border-b text-xs">
              <td className="py-2">{t.name}</td>
              <td className="py-2">{t.project}</td>
              <td className="py-2">{t.due}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default TaskList;

