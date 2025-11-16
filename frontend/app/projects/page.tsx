import React from "react";
import Sidebar from "../../components/Sidebar";
import TopNav from "../../components/TopNav";
import ProjectList from "../../components/ProjectList";

export default function ProjectsPage() {
  return (
    <div className="flex h-screen">
      <Sidebar />
      <div className="flex flex-1 flex-col">
        <TopNav />
        <main className="flex-1 overflow-auto bg-white p-6">
          <ProjectList />
        </main>
      </div>
    </div>
  );
}

