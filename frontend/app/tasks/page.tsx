import React from "react";
import Sidebar from "../../components/Sidebar";
import TopNav from "../../components/TopNav";
import TaskList from "../../components/TaskList";

export default function TasksPage() {
  return (
    <div className="flex h-screen">
      <Sidebar />
      <div className="flex flex-1 flex-col">
        <TopNav />
        <main className="flex-1 overflow-auto bg-white p-6">
          <TaskList />
        </main>
      </div>
    </div>
  );
}

