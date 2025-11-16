import React from "react";

const Sidebar: React.FC = () => {
  return (
    <aside className="flex w-64 flex-col border-r bg-gray-100">
      <div className="px-4 py-3 text-lg font-semibold">Asana Clone</div>
      <nav className="mt-2 flex-1 space-y-1 px-2 text-sm">
        <a href="/" className="block rounded px-2 py-1 hover:bg-gray-200">
          Home
        </a>
        <a href="/projects" className="block rounded px-2 py-1 hover:bg-gray-200">
          Projects
        </a>
        <a href="/tasks" className="block rounded px-2 py-1 hover:bg-gray-200">
          My Tasks
        </a>
      </nav>
    </aside>
  );
};

export default Sidebar;

