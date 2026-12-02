class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        # stack is the fleets

        # start from the furthest car
        #   check what point it reaches the target
        #   add it to curr where curr = []
        #   move down to next car and check if its on track to reaching target before or at the same time as the starting car
        #   if yes then append to curr, if no then stack.push(curr) and curr = []
        #   repeat
        cars = sorted(zip(position, speed))
        
        fleets = []
        curr_fleet = []
        leader_time = 0
        for i in range(len(cars)-1, -1, -1):
            # calculate how much time it takes to reach target
            current_position, current_speed = cars[i]
            time_required = (target-current_position)/math.ceil(current_speed)

            if not curr_fleet:
                # this is the leading car of the fleet
                curr_fleet.append(i)
                leader_time = time_required
            else:
                if time_required <= leader_time:
                    curr_fleet.append(i)
                else:
                    fleets.append(curr_fleet)
                    curr_fleet = [i]
                    leader_time = time_required
        
        if curr_fleet:
            fleets.append(curr_fleet)
        return len(fleets)