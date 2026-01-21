from agents import Runner, RunHooks


class mycustomRunhooks(RunHooks):
   def on_start(self,agents):
       print(f"starting run for agent: {agents.name}")

   def on_end(self,agents):
         print()