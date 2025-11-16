import React from "react";

const TopNav: React.FC = () => {
  return (
    <header className="flex items-center justify-between border-b bg-white px-4 py-2">
      <div className="text-sm font-semibold">Home</div>
      <div className="flex items-center space-x-3">
        <button
          className="rounded bg-asanaPurple px-3 py-1 text-sm font-medium text-white"
        >
          New Project
        </button>
        <div className="h-8 w-8 rounded-full bg-gray-300" aria-label="User avatar" />
      </div>
    </header>
  );
};

export default TopNav;

