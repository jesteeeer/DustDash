import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import simpledialog
from PIL import Image, ImageTk


class OsAlgorithm:
    def __init__(self, root):
        self.root = root
        self.root.title("OS Algorithm Calculator")
        self.root.geometry("1920x1080")
        self.root.configure(bg="#ffffff")


        # BG Image using Pillow
        self.orig_bg_image = Image.open("/Users/JESTER/OS/bg_image.png")
        self.orig_bg_image = self.orig_bg_image.resize((1570, 990))
        self.bg_image = ImageTk.PhotoImage(self.orig_bg_image)


        # BG Image Label
        self.bg_label = tk.Label(self.root, image=self.bg_image)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)


        # Load Icon Image
        self.icon_image = Image.open("/Users/JESTER/OS/icon.png")
        self.icon_image = self.icon_image.resize((30, 30))
        self.icon_image = ImageTk.PhotoImage(self.icon_image)


        # Create Label for algorithms
        self.create_label("First In First Out", 100, 200, lambda: self.toggle_fifo_frame())
        self.create_label("Least Frequently Used", 100, 300, lambda: self.toggle_lfu_frame())
        self.create_label("Worst Fit", 100, 400, lambda: self.toggle_wf_frame())  # Wrap in lambda




        # Footer label
        footer_label = tk.Label(root, text="Powered by Group 2", fg="white", bg="#070707", font=("Open Sans", 12, "bold"))
        footer_label.place(relx=0.5, rely=0.96, anchor="center")




        # Initialize Frames (hidden initially)
        self.fifo_frame = None
        self.lfu_frame = None
        self.wf_frame = None




    def create_label(self, text, x, y, command=None):
        icon_label = tk.Label(self.root, image=self.icon_image, bg="#070707")
        icon_label.place(x=x, y=y)




        text_label = tk.Label(self.root, text=text, fg="white", bg="#070707", font=("Helvetica", 20, "bold"))
        text_label.place(x=x + 50, y=y - 5)




        if command:
            text_label.bind("<Button-1>", lambda event: command())




    def toggle_fifo_frame(self, event=None):
        if self.fifo_frame:
            self.fifo_frame.place_forget()  # Hide FIFO if it's already visible
            self.fifo_frame = None  # Reset the FIFO frame reference
        else:
            # Hide LFU frame if visible
            if self.lfu_frame:
                self.lfu_frame.place_forget()
                self.lfu_frame = None
            if self.wf_frame:
                self.wf_frame.place_forget()
                self.wf_frame = None




            # Show the FIFO frame
            self.fifo_frame = tk.Frame(self.root, bg="white", width=900, height=600)
            self.fifo_frame.place(x=500, y=100)




            title_label = tk.Label(self.fifo_frame, text="First In First Out", font=("Helvetica", 25, "bold"), bg="white")
            title_label.pack(anchor="w", padx=10, pady=10)




            instruction_label = tk.Label(self.fifo_frame, text="Please input 20 reference strings and the number of frames not exceeding five.",
                                          font=("Helvetica", 12), bg="white")
            instruction_label.pack(anchor="w", padx=10, pady=1)




            input_frame = tk.Frame(self.fifo_frame, bg="white")
            input_frame.pack(anchor="w", padx=10, pady=1)




            frame_count_label = tk.Label(input_frame, text="Number of Frames:", font=("Helvetica", 12, "bold"), bg="white")
            frame_count_label.pack(side=tk.LEFT, padx=1)




            frame_count_entry = tk.Entry(input_frame, font=("Helvetica", 12), bg="silver", width=5)
            frame_count_entry.pack(side=tk.LEFT, padx=2)




            input_label = tk.Label(input_frame, text="Input Reference String:", font=("Helvetica", 12), bg="white")
            input_label.pack(side=tk.LEFT, anchor="w", padx=1)




            input_entry = tk.Entry(input_frame, font=("Helvetica", 12), bg="silver", width=30)
            input_entry.pack(side=tk.LEFT, anchor="w", padx=2, pady=1)




            calculate_button = tk.Button(input_frame, text="Calculate", font=("Helvetica", 8, "bold"), command=lambda: self.calculate_fifo(input_entry, frame_count_entry))
            calculate_button.pack(side=tk.LEFT, padx=2, pady=5)




            self.canvas = tk.Canvas(self.fifo_frame, width=720, height=300, bg="white")
            self.canvas.pack(pady=10)




    def toggle_lfu_frame(self, event=None):
        if self.lfu_frame:
            self.lfu_frame.place_forget()  # Hide LFU if it's already visible
            self.lfu_frame = None  # Reset the LFU frame reference
        else:
            # Hide FIFO frame if visible
            if self.fifo_frame:
                self.fifo_frame.place_forget()
                self.fifo_frame = None
            if self.wf_frame:
                self.wf_frame.place_forget()
                self.wf_frame = None




            # Show the LFU frame (similar to FIFO frame structure)
            self.lfu_frame = tk.Frame(self.root, bg="white", width=900, height=600)
            self.lfu_frame.place(x=500, y=100)








            title_label = tk.Label(self.lfu_frame, text="Least Frequently Used", font=("Helvetica", 25, "bold"), bg="white")
            title_label.pack(anchor="w", padx=10, pady=10)




            instruction_label = tk.Label(self.lfu_frame, text="Please input 20 reference strings and the number of frames not exceeding five.",
                                         font=("Helvetica", 12), bg="white")
            instruction_label.pack(anchor="w", padx=10, pady=1)




            input_frame = tk.Frame(self.lfu_frame, bg="white")
            input_frame.pack(anchor="w", padx=10, pady=1)




            frame_count_label = tk.Label(input_frame, text="Number of Frames:", font=("Helvetica", 12, "bold"), bg="white")
            frame_count_label.pack(side=tk.LEFT, padx=1)




            frame_count_entry = tk.Entry(input_frame, font=("Helvetica", 12), bg="silver", width=5)
            frame_count_entry.pack(side=tk.LEFT, padx=2)




            input_label = tk.Label(input_frame, text="Input Reference String:", font=("Helvetica", 12), bg="white")
            input_label.pack(side=tk.LEFT, anchor="w", padx=1)




            input_entry = tk.Entry(input_frame, font=("Helvetica", 12), bg="silver", width=30)
            input_entry.pack(side=tk.LEFT, anchor="w", padx=2, pady=1)




            calculate_button = tk.Button(input_frame, text="Calculate", font=("Helvetica", 8, "bold"), command=lambda: self.calculate_lfu(input_entry, frame_count_entry))
            calculate_button.pack(side=tk.LEFT, padx=2, pady=5)




            self.canvas = tk.Canvas(self.lfu_frame, width=720, height=300, bg="white")
            self.canvas.pack(pady=10)




    def toggle_wf_frame(self):
        # Create Worst Fit Frame if it doesn't exist
        if self.wf_frame:
            self.wf_frame.place_forget()  # Hide LFU if it's already visible
            self.wf_frame = None  # Reset the LFU frame reference
        else:
            # Hide other frames if visible
            if self.fifo_frame:
                self.fifo_frame.place_forget()
                self.fifo_frame = None
            if self.lfu_frame:
                self.lfu_frame.place_forget()
                self.lfu_frame = None


            self.wf_frame = tk.Frame(self.root, bg="white", width=800, height=750)
            self.wf_frame.place(x=500, y=40)


            title_label = tk.Label(self.wf_frame, text="Worst Fit", font=("Helvetica", 25, "bold"), bg="white")
            title_label.place(x=20, y=20)


            # Create Input Frame inside Worst Fit (Positioned at the top of the wf_frame)
            self.input_frame = tk.Frame(self.wf_frame, bg="#ffffff", width=1100, height=200)
            self.input_frame.place(x=20, y=70)


            # Create table for Job details
            columns = ("Job", "Memory Size (k)", "Burst Time", "Arrival Time")
            self.tree = ttk.Treeview(self.input_frame, columns=columns, show="headings", height=8)
            for col in columns:
                self.tree.heading(col, text=col)
                self.tree.column(col, width=150, anchor="center")
            self.tree.pack(fill="x", pady=10)


            # Memory Partitions Entry
            partition_label = tk.Label(self.input_frame, text="Memory Partitions (Comma-Separated):", font=("Arial", 12), bg="#e6e6e6")
            partition_label.pack(anchor="w", padx=10)


            self.partition_entry = tk.Entry(self.input_frame, font=("Helvetica", 12))
            self.partition_entry.pack(fill="x", padx=10)


            # OS Allocated Memory Entry
            os_label = tk.Label(self.input_frame, text="OS Allocated Memory (Single Partition):", font=("Arial", 12), bg="#e6e6e6")
            os_label.pack(anchor="w", padx=10, pady=(10, 0))


            self.os_memory_entry = tk.Entry(self.input_frame, font=("Helvetica", 12))
            self.os_memory_entry.pack(fill="x", padx=10)


            # Compute at Time Entry
            time_label = tk.Label(self.input_frame, text="Compute at Time (Max of 5):", font=("Helvetica", 12), bg="#e6e6e6")
            time_label.pack(anchor="w", padx=10, pady=(10, 0))


            self.time_entry = tk.Entry(self.input_frame, font=("Helvetica", 12))
            self.time_entry.pack(fill="x", padx=10)


            # Create a frame for buttons (to place Add Job and Compute button beside each other)
            button_frame = tk.Frame(self.input_frame, bg="#ffffff")
            button_frame.pack(pady=10)


            # Add Job Button
            add_job_button = tk.Button(button_frame, text="Add Job", font=("Helvetica", 12), command=self.add_wf_job)
            add_job_button.pack(side="left", padx=10)


            # Compute Worst Fit Button
            compute_button = tk.Button(button_frame, text="Compute Worst Fit", font=("Helvetica", 12), command=self.compute_worst_fit)
            compute_button.pack(side="left", padx=10)


            # Create Partition Table in Worst Fit Frame (Positioned at the bottom part of wf_frame)
            self.partition_table_frame = tk.Frame(self.wf_frame, bg="#ffffff", width=320, height=500)
            self.partition_table_frame.place(x=20, y=500)


            self.partition_table = ttk.Treeview(self.partition_table_frame, columns=["Partition", "t0", "t1", "t2", "t3", "t4", "t5"], show="headings")
            self.partition_table.pack(side="left", fill="both", expand=True)


            self.partition_table.heading("Partition", text="Partition")
            for col in ["t0", "t1", "t2", "t3", "t4", "t5"]:
                self.partition_table.heading(col, text=col)


            self.partition_table.column("Partition", width=120, anchor="center")
            for col in ["t0", "t1", "t2", "t3", "t4", "t5"]:
                self.partition_table.column(col, width=80, anchor="center")


            # Create Metrics Display Frame in Worst Fit Frame (Positioned to the right of the partition table)
            self.metrics_frame = tk.Frame(self.wf_frame, bg="#ffffff", width=300, height=500)
            self.metrics_frame.place(x=640, y=500)


            self.ef_label = tk.Label(self.metrics_frame, text="EF: 0", font=("Helvetica", 14))
            self.ef_label.pack(pady=10)


            self.if_label = tk.Label(self.metrics_frame, text="IF: 0", font=("Helvetica", 14))
            self.if_label.pack(pady=10)


            self.mut_label = tk.Label(self.metrics_frame, text="%MU: 0%", font=("Helvetica", 14))
            self.mut_label.pack(pady=10)


            # Starvation Label
            self.starvation_label = tk.Label(self.metrics_frame, text="Starvation: None", font=("Helvetica", 14), wraplength=280, justify="left")
            self.starvation_label.pack(pady=10)




    def add_wf_job(self):
        # Create a new window for job input
        job_window = tk.Toplevel(self.root)
        job_window.title("Add Job")




        # Set the dimensions and position of the "Add Job" window
        window_width = 400
        window_height = 300
        x_offset = 680  # Horizontal offset from the top-left corner of the screen
        y_offset = 300  # Vertical offset from the top-left corner of the screen
        job_window.geometry(f"{window_width}x{window_height}+{x_offset}+{y_offset}")




        # Create a frame for the job input fields
        job_input_frame = tk.Frame(job_window, bg="#f0f0f0", padx=10, pady=10)
        job_input_frame.pack(fill="both", expand=True)




        # Job Name
        tk.Label(job_input_frame, text="Job Name:", font=("Helvetica", 12), bg="#f0f0f0").grid(row=0, column=0, sticky="w", pady=5)
        job_name_entry = tk.Entry(job_input_frame, font=("Helvetica", 12))
        job_name_entry.grid(row=0, column=1, pady=5)




        # Memory Size
        tk.Label(job_input_frame, text="Memory Size (KB):", font=("Helvetica", 12), bg="#f0f0f0").grid(row=1, column=0, sticky="w", pady=5)
        mem_size_entry = tk.Entry(job_input_frame, font=("Helvetica", 12))
        mem_size_entry.grid(row=1, column=1, pady=5)




        # Burst Time
        tk.Label(job_input_frame, text="Burst Time (ms):", font=("Helvetica", 12), bg="#f0f0f0").grid(row=2, column=0, sticky="w", pady=5)
        burst_time_entry = tk.Entry(job_input_frame, font=("Helvetica", 12))
        burst_time_entry.grid(row=2, column=1, pady=5)




        # Arrival Time
        tk.Label(job_input_frame, text="Arrival Time (ms):", font=("Arial", 12), bg="#f0f0f0").grid(row=3, column=0, sticky="w", pady=5)
        arrival_time_entry = tk.Entry(job_input_frame, font=("Helvetica", 12))
        arrival_time_entry.grid(row=3, column=1, pady=5)




        # Save button to add job
        save_button = tk.Button(
            job_input_frame,
            text="Save Job",
            font=("Helvetica", 12),
            command=lambda: self.save_job(job_name_entry, mem_size_entry, burst_time_entry, arrival_time_entry, job_window),
        )
        save_button.grid(row=4, column=0, columnspan=2, pady=10)




        # Configure grid to center the button
        job_input_frame.grid_columnconfigure(0, weight=1)
        job_input_frame.grid_columnconfigure(1, weight=1)




    def save_job(self, job_name_entry, mem_size_entry, burst_time_entry, arrival_time_entry, job_window):
        # Retrieve input values
        job_name = job_name_entry.get()
        mem_size = mem_size_entry.get()
        burst_time = burst_time_entry.get()
        arrival_time = arrival_time_entry.get()




        # Validate input fields
        if not job_name or not mem_size or not burst_time or not arrival_time:
            messagebox.showerror("Error", "All fields must be filled.")
            return




        try:
            mem_size = int(mem_size)
            burst_time = int(burst_time)
            arrival_time = int(arrival_time)
        except ValueError:
            messagebox.showerror("Error", "Memory Size, Burst Time, and Arrival Time must be numbers.")
            return




        # Insert the job into the TreeView for Worst Fit
        self.tree.insert("", "end", values=(job_name, mem_size, burst_time, arrival_time))




        # Optionally, clear the input fields after saving
        job_name_entry.delete(0, tk.END)
        mem_size_entry.delete(0, tk.END)
        burst_time_entry.delete(0, tk.END)
        arrival_time_entry.delete(0, tk.END)




        # Close the job input window after saving
        job_window.destroy()




    def calculate_fifo(self, input_entry, frame_entry):
        input_numbers = input_entry.get()
        try:
            frame_count = int(frame_entry.get())
            if frame_count <= 0 or frame_count > 5:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid number of frames between 1 and 5.")
            return

        if not input_numbers.isdigit():
            messagebox.showerror("Invalid Input", "Please enter a valid reference string with digits only.")
            return

        numbers = list(map(int, input_numbers))
        total_numbers = len(numbers)

        if total_numbers == 0:
            messagebox.showerror("Invalid Input", "The reference string cannot be empty.")
            return

        frames = [-1] * frame_count
        page_faults = 0
        process_diagram = []
        pointer = 0

        # Construct the process diagram
        for num in numbers:
            if num not in frames:
                frames[pointer] = num
                pointer = (pointer + 1) % frame_count
                page_faults += 1
            process_diagram.append(list(frames))

        # Calculate page fault percentage
        page_fault_percentage = (page_faults / total_numbers) * 100

        # Clear the canvas and display the results
        self.canvas.delete("all")
        x_offset = 10
        y_offset = 30

        # Display input reference string
        self.canvas.create_text(x_offset, y_offset, anchor="w", text="Reference String:", font=("Helvetica", 12, "bold"))
        self.canvas.create_text(x_offset + 200, y_offset, anchor="w", text=" ".join(map(str, numbers)), font=("Helvetica", 12))

        # Display process diagram headers
        self.canvas.create_text(x_offset, y_offset + 30, anchor="w", text="Frames:", font=("Helvetica", 12, "bold"))
        for i in range(frame_count):
            self.canvas.create_text(x_offset + 50, y_offset + 60 + i * 30, anchor="w", text=f"Frame {i+1}", font=("Helvetica", 10))

        # Render the grid for each frame and reference string
        for step, frame_state in enumerate(process_diagram):
            self.canvas.create_text(x_offset + 100 + step * 30, y_offset + 30, anchor="w", text=str(numbers[step]), font=("Helvetica", 10, "bold"))
            for frame_index, frame_value in enumerate(frame_state):
                self.canvas.create_rectangle(
                    x_offset + 100 + step * 30, y_offset + 50 + frame_index * 30,
                    x_offset + 130 + step * 30, y_offset + 70 + frame_index * 30, fill="white"
                )
                frame_text = str(frame_value) if frame_value != -1 else ""
                self.canvas.create_text(x_offset + 115 + step * 30, y_offset + 60 + frame_index * 30, text=frame_text, font=("Helvetica", 10))

        # Display page fault summary
        y_offset += 50 + frame_count * 30
        self.canvas.create_text(
            x_offset, y_offset + 20, anchor="w",
            text=f"Total Page Faults: {page_faults}",
            font=("Helvetica", 14, "bold")
        )
        self.canvas.create_text(
            x_offset, y_offset + 50, anchor="w",
            text=f"Page Fault Percentage: ({page_faults}/{total_numbers}) * 100 = {page_fault_percentage:.2f}%",
            font=("Helvetica", 14, "bold")
        )

    def calculate_lfu(self, input_entry, frame_entry):
        # Initialize memory and frequency
        memory = [-1] * frame_count  # Memory with fixed positions
        frequency = {}  # Frequency of pages
        page_faults = 0  # Total page faults
        process_diagram = []  # Record of memory state at each step

        for i, page in enumerate(reference_string):
            # Determine the remaining references of pages in memory
            remaining_references = {
                p: reference_string[i + 1:].count(p) for p in memory if p != -1
            }

            if page in memory:
                # Page hit: increment its frequency
                frequency[page] += 1
            else:
                # Page fault occurs
                page_faults += 1

                if -1 in memory:
                    # Empty slot available: add the page
                    empty_index = memory.index(-1)
                    memory[empty_index] = page
                    frequency[page] = 1
                else:
                    # Memory is full, find a page to replace
                    # Find the least frequently used page
                    min_frequency = min(frequency.values())
                    least_frequent_pages = [
                        p for p in memory if frequency[p] == min_frequency
                    ]

                    # Among least frequently used pages, check for those with no remaining references
                    no_remaining_pages = [
                        p for p in least_frequent_pages if remaining_references.get(p, 0) == 0
                    ]

                    # Select the page to replace
                    if no_remaining_pages:
                        to_replace = no_remaining_pages[0]  # FIFO among pages with no remaining references
                    else:
                        to_replace = least_frequent_pages[0]  # FIFO among least frequently used pages

                    # Replace the page and maintain its position
                    replace_index = memory.index(to_replace)
                    memory[replace_index] = page
                    del frequency[to_replace]
                    frequency[page] = 1

            # Record the current memory state
            process_diagram.append(memory[:])

        # Calculate fault percentage
        total_references = len(reference_string)
        fault_percentage = (page_faults / total_references) * 100

        return page_faults, fault_percentage, process_diagram

    # Function to display the results on the canvas
    def display_lfu_results(self, reference_string, frame_count):
        reference_numbers = list(map(int, reference_string))
        total_numbers = len(reference_numbers)

        if total_numbers == 0:
            messagebox.showerror("Invalid Input", "The reference string cannot be empty.")
            return

        page_faults, fault_percentage, process_diagram = lfu_page_replacement_with_position(reference_numbers, frame_count)

        # Clear the canvas and display the results
        self.canvas.delete("all")
        x_offset = 10
        y_offset = 30

        # Display input reference string
        self.canvas.create_text(x_offset, y_offset, anchor="w", text="Reference String:", font=("Helvetica", 12, "bold"))
        self.canvas.create_text(x_offset + 200, y_offset, anchor="w", text=" ".join(map(str, reference_numbers)), font=("Helvetica", 12))

        # Display process diagram headers
        self.canvas.create_text(x_offset, y_offset + 30, anchor="w", text="Frames:", font=("Helvetica", 12, "bold"))
        for i in range(frame_count):
            self.canvas.create_text(x_offset + 50, y_offset + 60 + i * 30, anchor="w", text=f"Frame {i+1}", font=("Helvetica", 10))

        # Render the grid for each frame and reference string
        for step, frame_state in enumerate(process_diagram):
            self.canvas.create_text(x_offset + 100 + step * 30, y_offset + 30, anchor="w", text=str(reference_numbers[step]), font=("Helvetica", 10, "bold"))
            for frame_index, frame_value in enumerate(frame_state):
                self.canvas.create_rectangle(
                    x_offset + 100 + step * 30, y_offset + 50 + frame_index * 30,
                    x_offset + 130 + step * 30, y_offset + 70 + frame_index * 30, fill="white"
                )
                frame_text = str(frame_value) if frame_value != -1 else ""
                self.canvas.create_text(x_offset + 115 + step * 30, y_offset + 60 + frame_index * 30, text=frame_text, font=("Helvetica", 10))

        # Display page fault summary
        y_offset += 50 + frame_count * 30
        self.canvas.create_text(
            x_offset, y_offset + 20, anchor="w",
            text=f"Total Page Faults: {page_faults}",
            font=("Helvetica", 14, "bold")
        )
        self.canvas.create_text(
            x_offset, y_offset + 50, anchor="w",
            text=f"Page Fault Percentage: ({page_faults}/{total_numbers}) * 100 = {fault_percentage:.2f}%",
            font=("Helvetica", 14, "bold")
        )

    def compute_worst_fit(self):
        try:
            # Get Jobs from the Worst Fit TreeView
            jobs = [self.tree.item(item, "values") for item in self.tree.get_children()]


            if not jobs:
                messagebox.showwarning("Warning", "No jobs found in the Worst Fit TreeView!")
                return

            # Get memory partitions and compute time
            partitions = list(map(int, self.partition_entry.get().split(",")))
            os_memory = int(self.os_memory_entry.get()) if self.os_memory_entry.get().isdigit() else 0

            # Remove the OS allocated memory from partitions
            if os_memory in partitions:
                partitions.remove(os_memory)

            # Compute time
            compute_time = int(self.time_entry.get())

            # Sort jobs by arrival time (FCFS logic)
            jobs = sorted(jobs, key=lambda x: (int(x[3]), jobs.index(x)))

            # Initialize memory usage and allocation
            memory_usage = {t: [None] * len(partitions) for t in range(compute_time + 1)}
            allocation = [None] * len(partitions)
            occupied_time = [0] * len(partitions)

            # Track starvation jobs
            starved_jobs = []

            # Allocate memory using Worst Fit
            for job in jobs:
                job_name, mem_size, burst_time, arrival_time = job
                mem_size, burst_time, arrival_time = map(int, [mem_size, burst_time, arrival_time])


                # Skip jobs arriving after compute time
                if arrival_time > compute_time:
                    continue


                # Find the largest available partition for the job (Worst Fit Logic)
                largest_index = -1
                for i in range(len(partitions)):
                    if occupied_time[i] <= arrival_time and partitions[i] >= mem_size:
                        if largest_index == -1 or partitions[i] > partitions[largest_index]:
                            largest_index = i


                if largest_index == -1:
                    # No suitable partition found for this job, add to starvation
                    starved_jobs.append(job_name)
                    continue
                else:
                    # Allocate the job to the largest partition
                    allocation[largest_index] = job_name
                    for t in range(arrival_time, min(arrival_time + burst_time, compute_time + 1)):
                        memory_usage[t][largest_index] = job_name
                    occupied_time[largest_index] = arrival_time + burst_time


            # Update the Partition Table dynamically
            self.partition_table.delete(*self.partition_table.get_children())  # Clear previous data
            for i, partition in enumerate(partitions):
                row_data = [f"Partition {partition}"] + [
                    memory_usage[t][i] if memory_usage[t][i] else "-" for t in range(compute_time + 1)
                ]
                self.partition_table.insert("", "end", values=row_data)


            # Calculate fragmentation and memory usage for compute time
            internal_frag = 0
            external_frag = 0
            total_memory = sum(partitions) + os_memory  # Include OS memory in total memory


            # Calculate used memory at compute time
            used_memory = os_memory  # Start with OS memory
            for i in range(len(partitions)):
                if memory_usage[compute_time][i] is not None:
                    # Job is allocated to this partition at compute time
                    allocated_job_name = memory_usage[compute_time][i]
                    allocated_job = next((job for job in jobs if job[0] == allocated_job_name), None)
                    if allocated_job:
                        allocated_size = int(allocated_job[1])
                        used_memory += allocated_size
                        internal_frag += partitions[i] - allocated_size  # Unused space in allocated partition
                else:
                    # Partition is unoccupied at compute time
                    external_frag += partitions[i]


            # Calculate % Memory Utilization
            memory_utilization = (used_memory / total_memory) * 100
            self.mut_label.config(text=f"%MU: {memory_utilization:.2f}%")


            # Update the metrics
            self.ef_label.config(text=f"EF: {external_frag}")
            self.if_label.config(text=f"IF: {internal_frag}")


            # Update the starvation label
            if starved_jobs:
                self.starvation_label.config(text=f"Starvation: {', '.join(starved_jobs)}")
            else:
                self.starvation_label.config(text="Starvation: None")


        except ValueError:
            messagebox.showerror("Input Error", "Ensure all inputs (partitions, compute time) are valid numbers!")
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred: {str(e)}")






    def display_results(self, numbers, frames, page_faults, page_fault_percentage):
        self.canvas.delete("all")
        x_offset = 10
        y_offset = 30




        self.canvas.create_text(x_offset, y_offset, anchor="w", text="Reference String:", font=("Helvetica", 12, "bold"))
        self.canvas.create_text(x_offset + 200, y_offset, anchor="w", text=" ".join(map(str, numbers)), font=("Helvetica", 12))




        self.canvas.create_text(x_offset, y_offset + 30, anchor="w", text="Frames:", font=("Helvetica", 12, "bold"))
        for i in range(len(frames)):
            self.canvas.create_text(x_offset + 50, y_offset + 60 + i * 30, anchor="w", text=f"Frame {i+1}", font=("Helvetica", 10))




        for i, frame_state in enumerate(frames):
            self.canvas.create_rectangle(
                x_offset + 100 + i * 30, y_offset + 50 + i * 30,
                x_offset + 130 + i * 30, y_offset + 70 + i * 30, fill="white"
            )
            frame_text = str(frame_state) if frame_state != -1 else ""
            self.canvas.create_text(x_offset + 115 + i * 30, y_offset + 60 + i * 30, text=frame_text, font=("Helvetica", 10))




        y_offset += 50 + len(frames) * 30
        self.canvas.create_text(x_offset, y_offset + 20, anchor="w", text=f"Total Page Faults: {page_faults}", font=("Helvetica", 14, "bold"))
        self.canvas.create_text(x_offset, y_offset + 50, anchor="w", text=f"Page Fault Percentage: ({page_faults}/20) * 100 = {page_fault_percentage:.2f}%", font=("Helvetica", 14, "bold"))


if __name__ == "__main__":
    root = tk.Tk()
    app = OsAlgorithm(root)
    root.mainloop()

