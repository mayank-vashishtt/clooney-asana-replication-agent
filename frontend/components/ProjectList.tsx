import React from "react";

const ProjectList: React.FC = () => {
  const projects = [
    { id: 1, name: "Sample Project", owner: "You", createdAt: "Jan 1" },
  ];

  return (
    <div>
      <h1 className="mb-4 text-xl font-semibold">Projects</h1>
      <table className="min-w-full text-left text-sm">
        <thead>
          <tr className="border-b text-xs text-gray-500">
            <th className="py-2">Name</th>
            <th className="py-2">Owner</th>
            <th className="py-2">Created</th>
          </tr>
        </thead>
        <tbody>
          {projects.map((p) => (
            <tr key={p.id} className="border-b text-xs">
              <td className="py-2">{p.name}</td>
              <td className="py-2">{p.owner}</td>
              <td className="py-2">{p.createdAt}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default ProjectList;

