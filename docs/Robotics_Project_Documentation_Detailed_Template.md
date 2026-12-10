# ROBOTICS PROJECT DOCUMENTATION

## Detailed Markdown Template

> **Purpose:** This template guides the planning, design, construction,
> programming, implementation, testing, and documentation of a robotics
> project. Replace every bracketed placeholder with project-specific
> information. Remove instructional notes before final submission if
> your instructor requires a clean report.
>
> **Important:** Do not invent test results, component specifications,
> costs, citations, or achievements. Clearly label estimates, proposed
> designs, and features that have not yet been implemented.

------------------------------------------------------------------------

# TITLE PAGE

**\[INSERT INSTITUTION LOGO\]**

**\[NAME OF INSTITUTION\]**\
**\[COLLEGE / DEPARTMENT\]**

# ROBOTICS PROJECT DOCUMENTATION

## \[PROJECT TITLE\]

A project documentation submitted in partial fulfillment of the
requirements for **\[SUBJECT / COURSE\]**.

**Prepared by:** - \[NAME OF STUDENT 1\] - \[NAME OF STUDENT 2\] -
\[NAME OF STUDENT 3\]

**Submitted to:**\
\[INSTRUCTOR / ADVISER\]

**\[MONTH YEAR\]**

------------------------------------------------------------------------

# TABLE OF CONTENTS

> In a word processor, generate the table of contents after applying
> heading styles. In Markdown viewers, use the headings and navigation
> panel.

1.  [Project Overview](#1-project-overview)
2.  [Introduction and Rationale](#2-introduction-and-rationale)
3.  [Related Literature and Existing
    Systems](#3-related-literature-and-existing-systems)
4.  [Requirements Analysis](#4-requirements-analysis)
5.  [System Design and Architecture](#5-system-design-and-architecture)
6.  [Hardware Design](#6-hardware-design)
7.  [Software Design and
    Development](#7-software-design-and-development)
8.  [Methodology and Implementation](#8-methodology-and-implementation)
9.  [Testing and Evaluation](#9-testing-and-evaluation)
10. [Results and Discussion](#10-results-and-discussion)
11. [Project Management](#11-project-management)
12. [Conclusion and Recommendations](#12-conclusion-and-recommendations)
13. [References](#13-references)
14. [Appendices](#14-appendices)

------------------------------------------------------------------------

# 1. PROJECT OVERVIEW

## 1.1 Project Title

**\[Enter the complete and final title of the robotics project.\]**

The title should communicate the robot's main function, purpose, or
intended application. Keep it specific and understandable.

## 1.2 Project Description

\[Provide a concise but informative description of the proposed or
completed robot.\]

Discuss: - What the robot is and what it is designed to do. - The main
problem, task, or need it addresses. - The intended operating
environment. - The major hardware and software technologies involved. -
The most important features or capabilities. - Whether the project is a
concept, prototype, partially working system, or completed system.

## 1.3 Project Type

Select and describe the category that best fits the project.

Examples: - Autonomous robot - Manually controlled robot - Assistive
robot - Educational robot - Industrial or service robot - Internet of
Things (IoT) robot - AI-enabled robot - Mobile robot - Robotic arm or
manipulator

**Project classification:** \[Enter type and explain why it applies.\]

## 1.4 Intended Users / Stakeholders

Identify the people or groups who will operate, benefit from, maintain,
supervise, or be affected by the robot.

  -----------------------------------------------------------------------
  User / Stakeholder      Role or Interest        Expected Benefit /
                                                  Responsibility
  ----------------------- ----------------------- -----------------------
  \[Primary user\]        \[How the person uses   \[Expected benefit\]
                          the robot\]             

  \[Secondary user\]      \[Role\]                \[Benefit or
                                                  responsibility\]

  \[Technician /          \[Maintenance or        \[Responsibility\]
  administrator\]         supervision role\]      
  -----------------------------------------------------------------------

## 1.5 Project Setting / Location

**Intended location:** \[School laboratory, home, workplace, outdoor
area, etc.\]

Describe the physical environment in which the robot is expected to
operate. Include relevant conditions such as available space, floor or
surface type, lighting, obstacles, network availability, power access,
and environmental restrictions.

## 1.6 Project Summary: What Does the Robot Do and What Problem Does It Address?

\[Summarize the project in one or more paragraphs.\]

A useful summary should answer: 1. What problem or task is being
addressed? 2. Who experiences the problem? 3. How does the robot perform
its task? 4. What inputs does it receive? 5. What processing or
decisions does it perform? 6. What outputs or actions does it produce?
7. What is the expected or demonstrated result?

------------------------------------------------------------------------

# 2. INTRODUCTION AND RATIONALE

## 2.1 Background of the Study / Project

\[Explain the situation, need, or problem that motivated the project.\]

Recommended discussion: - Introduce the general field or application of
robotics relevant to the project. - Describe the current process or
situation related to the problem. - Explain the difficulties,
inefficiencies, risks, or limitations of the current approach. - Discuss
why a robotic solution may be useful. - Introduce the proposed robot and
its intended contribution. - Support factual claims with credible
references where appropriate.

Move from the general context to the specific problem the project
intends to address.

## 2.2 Problem Statement

Clearly identify the main problem and its specific aspects.

**General problem:**\
\[State the main issue in a direct and measurable way.\]

**Specific problems:** 1. \[Specific issue or difficulty.\] 2. \[Another
issue.\] 3. \[Another issue.\]

Avoid describing a solution as if it were already a problem. Explain the
actual situation that makes the project necessary.

## 2.3 General Objective

\[State the overall purpose of the project in one clear sentence.\]

Begin with an action verb such as **design**, **develop**,
**construct**, **implement**, or **evaluate**.

**Example structure:**\
"To design and develop a \[type of robot\] that can \[main function\] in
order to \[intended purpose\]."

## 2.4 Specific Objectives

List measurable objectives that collectively support the general
objective.

1.  To identify and analyze the hardware and software requirements of
    the proposed robot.
2.  To design the robot's mechanical structure, electronic connections,
    and system architecture.
3.  To develop the program responsible for \[specific robot function\].
4.  To integrate the hardware components and software modules into a
    working prototype.
5.  To test and evaluate the robot based on \[accuracy, response time,
    reliability, task completion, or other relevant criteria\].
6.  To document the implementation process, test results, limitations,
    and recommendations.

> Customize these objectives to match the actual project. Each objective
> should be achievable and verifiable. Do not include features that are
> outside the project's scope.

## 2.5 Scope of the Project

Define what the project includes.

Discuss: - Main functions and features to be implemented. - Hardware
components included. - Software, algorithms, and communication
technologies used. - Intended users and operating environment. - Tasks
the robot is expected to perform. - Testing activities and evaluation
criteria. - Project boundaries, such as prototype scale or available
resources.

**Included in the project:** - \[Function or feature 1\] - \[Function or
feature 2\] - \[Hardware or software element\]

## 2.6 Limitations and Assumptions

Describe conditions that restrict the project's operation or
development.

**Limitations** may include: - Limited development time or budget. -
Restricted sensor range or accuracy. - Limited battery capacity or
operating duration. - Dependence on Wi-Fi, Bluetooth, GPS, lighting, or
other environmental conditions. - Prototype-scale construction or
limited testing opportunities. - Features that are not included in the
current version.

**Assumptions** may include: - The robot will be used under specified
operating conditions. - Components will receive their required voltage
and current. - Users will follow the operating instructions. - The
testing environment will be reasonably controlled.

Clearly distinguish actual limitations from assumptions and avoid
presenting assumptions as proven facts.

## 2.7 Significance of the Project

Explain how the project may benefit relevant groups.

  -----------------------------------------------------------------------
  Beneficiary                         Possible Significance
  ----------------------------------- -----------------------------------
  \[Primary users\]                   \[How the robot may help them\]

  \[Institution / organization\]      \[Possible operational or
                                      educational benefit\]

  \[Students / developers\]           \[Technical knowledge and practical
                                      experience gained\]

  \[Future researchers\]              \[How the project may serve as a
                                      reference or starting point\]
  -----------------------------------------------------------------------

Only claim benefits that are reasonably connected to the project's
actual capabilities.

## 2.8 Definition of Terms

Define technical terms, abbreviations, and project-specific concepts
used in the documentation.

  Term                        Definition in the Context of This Project
  --------------------------- -------------------------------------------
  Robotics                    \[Definition\]
  Microcontroller             \[Definition\]
  Sensor                      \[Definition\]
  Actuator                    \[Definition\]
  \[Project-specific term\]   \[Definition\]

Use clear definitions and cite sources when a definition is taken from a
publication or technical reference.

------------------------------------------------------------------------

# 3. RELATED LITERATURE AND EXISTING SYSTEMS

## 3.1 Related Studies and Technologies

Review research papers, technical publications, books, standards, and
credible documentation related to the project's problem and
technologies.

For each source, discuss: - Author(s) and year of publication. - Purpose
or research problem. - Methods, technologies, or components used. -
Important findings or capabilities. - Relevance to the proposed
project. - Limitations or aspects that remain unresolved.

Organize the discussion by topic or theme instead of presenting
unrelated summaries. Cite every source using the citation style required
by the instructor.

## 3.2 Existing Robotics Projects / Products

Describe existing robots, prototypes, or commercial products that
perform similar or related tasks.

For each system, identify: - Name and developer / manufacturer. - Main
purpose and intended users. - Important functions. - Hardware and
software technologies. - Operating environment. - Strengths and
limitations. - Features that are relevant to the proposed project.

Use reliable sources such as official product documentation, research
publications, and technical reports.

## 3.3 Comparison of Existing Systems

Compare relevant systems using consistent criteria.

  --------------------------------------------------------------------------------
  System / Study Main Features  Technology Used  Strengths       Limitations / Gap
  -------------- -------------- ---------------- --------------- -----------------
  \[System 1\]   \[Features\]   \[Tools /        \[Strengths\]   \[Limitations\]
                                components\]                     

  \[System 2\]   \[Features\]   \[Tools /        \[Strengths\]   \[Limitations\]
                                components\]                     

  \[System 3\]   \[Features\]   \[Tools /        \[Strengths\]   \[Limitations\]
                                components\]                     

  **Proposed     \[Planned or   \[Project        \[Expected or   \[Known
  project**      implemented    technologies\]   demonstrated    limitation / item
                 features\]                      benefit\]       to evaluate\]
  --------------------------------------------------------------------------------

Compare only features that are supported by available evidence. Identify
whether information is published, manufacturer-reported, or personally
tested.

## 3.4 Synthesis and Identified Project Gap

Summarize what the reviewed studies and systems collectively
demonstrate.

Explain: - Which approaches or technologies are commonly used. - Which
features appear effective or useful. - What limitations are repeatedly
observed. - What need or opportunity remains insufficiently addressed. -
How the proposed project responds to the identified gap. - What the
proposed project does differently, if anything.

The project gap should follow logically from the reviewed sources. Do
not claim that a feature is unique unless the research supports that
claim.

------------------------------------------------------------------------

# 4. REQUIREMENTS ANALYSIS

## 4.1 Functional Requirements

Functional requirements describe **what the robot must do**. Write each
requirement as a clear, testable statement, preferably beginning with
"The robot shall..."

  -----------------------------------------------------------------------
  ID                Requirement /     Priority          Verification
                    System Behavior                     Method
  ----------------- ----------------- ----------------- -----------------
  FR-01             The robot shall   High              \[Test /
                    \[required                          demonstration\]
                    behavior\].                         

  FR-02             The robot shall   Medium            \[Test /
                    \[required                          inspection\]
                    behavior\].                         

  FR-03             The robot shall   Low               \[Test /
                    \[required                          demonstration\]
                    behavior\].                         
  -----------------------------------------------------------------------

**Priority guide:** - **High:** Essential for the robot's primary
operation. - **Medium:** Important but not required for the minimum
working system. - **Low:** Optional or planned enhancement.

Every requirement should be specific enough to verify.

## 4.2 Non-Functional Requirements

Non-functional requirements describe the expected quality, constraints,
and operating characteristics of the system.

  -----------------------------------------------------------------------
  Category                Requirement / Target    How It Will Be Checked
  ----------------------- ----------------------- -----------------------
  Performance             \[e.g., response time   \[Measurement\]
                          or operating speed      
                          target\]                

  Reliability             \[Expected operation    \[Repeated test\]
                          and error handling\]    

  Safety                  \[Safe operating        \[Inspection / test\]
                          conditions and          
                          safeguards\]            

  Usability               \[Ease of operation and \[User evaluation\]
                          clarity of controls\]   

  Maintainability         \[Modular code and      \[Design / code
                          replaceable parts\]     review\]

  Power efficiency        \[Expected power use or \[Measurement\]
                          operating duration\]    

  Portability             \[Size, weight, or      \[Measurement /
                          transport requirement\] inspection\]
  -----------------------------------------------------------------------

Set realistic targets based on the project's resources and intended use.

## 4.3 User Requirements and Use Cases

Identify the actors and the actions they perform when interacting with
the robot.

  -----------------------------------------------------------------------
  Use Case ID       Actor             Action / Goal     Expected System
                                                        Response
  ----------------- ----------------- ----------------- -----------------
  UC-01             \[Operator\]      Start the robot   Robot initializes
                                                        and enters a safe
                                                        state.

  UC-02             \[Operator\]      Send a command    Robot processes
                                                        the command and
                                                        responds as
                                                        designed.

  UC-03             \[User /          \[Action\]        \[Expected
                    operator\]                          response\]
  -----------------------------------------------------------------------

For important use cases, provide a short description:

**Use Case UC-01: \[Use Case Name\]** - **Actor:** \[Person or external
system\] - **Precondition:** \[What must be true before the action\] -
**Main flow:** \[Step-by-step interaction\] - **Expected result:**
\[Successful outcome\] - **Alternative / exception flow:** \[What
happens if the action fails\]

## 4.4 Constraints, Assumptions, and Dependencies

Document factors that affect design or implementation.

-   **Technical constraints:** \[Controller limits, memory, sensor
    range, communication range, etc.\]
-   **Budget constraints:** \[Available funds and component
    availability.\]
-   **Time constraints:** \[Project deadline and development schedule.\]
-   **Environmental constraints:** \[Surface, lighting, space, weather,
    or network conditions.\]
-   **Assumptions:** \[Conditions treated as true for development or
    testing.\]
-   **Dependencies:** \[Libraries, power sources, networks, external
    devices, or services required.\]

------------------------------------------------------------------------

# 5. SYSTEM DESIGN AND ARCHITECTURE

## 5.1 Overall System Description

Describe the robot as a complete system.

Explain: - Main hardware and software components. - How the components
are connected. - How inputs are collected. - How the controller
processes information. - How decisions are made. - How outputs are
generated. - How the user interacts with the system. - How the system
handles errors or unsafe conditions.

Describe the complete operation from startup to shutdown.

## 5.2 System Block Diagram

**\[INSERT SYSTEM BLOCK DIAGRAM HERE\]**

The diagram should show the major functional blocks and the direction of
information or control flow. Depending on the project, include: - Power
supply. - Sensors and input devices. - Main controller. - Processing or
decision-making module. - Motor driver and actuators. - Communication
module. - User interface or output devices.

**Figure 1.** System block diagram of \[Project Title\].

## 5.3 System Architecture Diagram

**\[INSERT SYSTEM ARCHITECTURE DIAGRAM HERE\]**

Show the relationship among hardware, firmware, software modules, and
external services. Label interfaces and communication paths where
applicable.

**Figure 2.** System architecture of \[Project Title\].

## 5.4 Operational Flowchart

**\[INSERT OPERATIONAL FLOWCHART HERE\]**

The flowchart should represent the robot's actual operating sequence.
Include: 1. Start and initialization. 2. Component and sensor checks. 3.
Input collection. 4. Decision or control processing. 5. Actuator or
output operation. 6. Repeated monitoring, if applicable. 7. Error
handling and emergency stop. 8. Safe shutdown or end state.

**Figure 3.** Operational flowchart of the robot.

## 5.5 Data Flow / Signal Flow Description

Explain how information and control signals travel through the system.

Example structure: 1. A sensor or user interface generates an input. 2.
The input is transmitted to the controller through \[interface\]. 3. The
controller reads and processes the input. 4. The program evaluates the
input against the programmed conditions. 5. The controller sends a
command to \[driver / output module\]. 6. The output device performs the
required action. 7. Feedback is collected, if supported, and the cycle
continues.

Replace this example with the actual signal flow of the project.

## 5.6 Input--Process--Output (IPO) Model

  -----------------------------------------------------------------------
  Input                   Process                 Output
  ----------------------- ----------------------- -----------------------
  \[Sensor readings /     \[Controller logic /    \[Motor action /
  user command\]          algorithm\]             display / alert\]

  \[Additional input\]    \[Processing            \[Resulting output\]
                          performed\]             
  -----------------------------------------------------------------------

Explain each row briefly. Ensure that the listed outputs are actually
produced by the described process.

## 5.7 Operating Modes

Describe the operating modes supported by the robot.

  -----------------------------------------------------------------------
  Mode              Description       Entry Condition   Expected Behavior
  ----------------- ----------------- ----------------- -----------------
  Standby           \[Robot is        \[Power-on /      \[Outputs remain
                    waiting\]         idle\]            in safe state\]

  Manual            \[Operator        \[Manual mode     \[Responds to
                    controls robot\]  selected\]        operator
                                                        commands\]

  Autonomous        \[Robot performs  \[Autonomous mode \[Follows
                    tasks             selected\]        programmed
                    automatically\]                     logic\]

  Emergency stop    \[Safety stop     \[Stop activated  \[Motion and
                    state\]           / critical        hazardous outputs
                                      fault\]           stop\]

  Shutdown          \[System is       \[Shutdown        \[System powers
                    turned off\]      command\]         down safely\]
  -----------------------------------------------------------------------

Remove modes that do not apply. Describe the actual behavior, not merely
the mode name.

------------------------------------------------------------------------

# 6. HARDWARE DESIGN

## 6.1 Bill of Materials (BOM)

List all physical components and materials required to build the robot.

  -------------------------------------------------------------------------------------
            No. Component /         Quantity Purpose             Estimated Source
                Model                                             Cost (₱) 
  ------------- -------------- ------------- --------------- ------------- ------------
              1 \[Controller         \[Qty\] \[Main           \[₱ amount\] \[Supplier /
                board\]                      control\]                     link\]

              2 \[Sensor\]           \[Qty\] \[Input /        \[₱ amount\] \[Supplier /
                                             detection\]                   link\]

              3 \[Motor /            \[Qty\] \[Movement /     \[₱ amount\] \[Supplier /
                actuator\]                   action\]                      link\]

              4 \[Power supply       \[Qty\] \[Power\]        \[₱ amount\] \[Supplier /
                / battery\]                                                link\]

              5 \[Chassis /          \[Qty\] \[Structure\]    \[₱ amount\] \[Supplier /
                frame\]                                                    link\]

              6 \[Other              \[Qty\] \[Purpose\]      \[₱ amount\] \[Supplier /
                component\]                                                link\]
  -------------------------------------------------------------------------------------

Include small but necessary items such as wires, connectors, fasteners,
switches, motor drivers, and mounting materials. Distinguish estimated
prices from actual purchase prices.

## 6.2 Hardware Component Specifications

Record the specifications that matter to the project.

  -----------------------------------------------------------------------
  Component         Key               Operating Voltage Role in the
                    Specifications    / Interface       Project
  ----------------- ----------------- ----------------- -----------------
  \[Controller      \[Model,          \[Voltage / USB / \[Control and
  board\]           processor,        GPIO\]            processing\]
                    memory, I/O\]                       

  \[Sensor\]        \[Range,          \[Voltage /       \[Detection /
                    accuracy,         signal            measurement\]
                    response time\]   interface\]       

  \[Actuator\]      \[Type, torque,   \[Voltage /       \[Movement /
                    speed, rating\]   driver\]          operation\]

  \[Power source\]  \[Voltage,        \[Output          \[Supplies
                    capacity, current connection\]      power\]
                    rating\]                            
  -----------------------------------------------------------------------

Use manufacturer datasheets or official documentation when recording
technical specifications. Do not guess electrical ratings.

## 6.3 Circuit / Wiring Diagram

**\[INSERT CLEAR, LABELED CIRCUIT OR WIRING DIAGRAM HERE\]**

The diagram should: - Show every relevant component. - Label power,
ground, and signal connections. - Identify controller pins. - Identify
motor drivers and external power connections. - Show common ground
connections where required. - Include voltage or power labels. - Be
readable and consistent with the actual prototype.

**Figure 4.** Circuit and wiring diagram of \[Project Title\].

## 6.4 Pin Assignment and Connection Table

  Device             Pin / Terminal   Controller Pin          Connection Notes
  ------------------ ---------------- ----------------------- -----------------------
  \[Sensor\]         VCC              \[Pin / supply\]        \[Required voltage\]
  \[Sensor\]         GND              \[GND\]                 \[Ground connection\]
  \[Sensor\]         Signal           \[GPIO / analog pin\]   \[Signal type\]
  \[Motor driver\]   Input            \[Controller pin\]      \[Control signal\]
  \[Other device\]   \[Terminal\]     \[Pin\]                 \[Notes\]

Verify all pin assignments against the board pinout and component
datasheets before applying power.

## 6.5 Mechanical Design / Chassis Description

Describe the robot's physical construction.

Include: - Overall shape and dimensions. - Materials used for the frame
or chassis. - Component placement and mounting. - Wheel, track, arm, or
movement mechanism, if applicable. - Sensor placement and field of
view. - Protection for exposed electronics and moving parts. -
Accessibility for maintenance and battery replacement.

**\[INSERT MECHANICAL DRAWING / CAD IMAGE / DIMENSIONED SKETCH HERE\]**

**Figure 5.** Mechanical design of the robot.

## 6.6 Power Supply and Power Budget

Explain how the robot receives and distributes electrical power.

  -----------------------------------------------------------------------------
  Component             Operating      Typical /       Quantity Estimated Total
                          Voltage  Rated Current                        Current
  ---------------- -------------- -------------- -------------- ---------------
  \[Controller\]            \[V\]    \[A or mA\]        \[Qty\]       \[Value\]

  \[Sensor\]                \[V\]    \[A or mA\]        \[Qty\]       \[Value\]

  \[Motor /                 \[V\]    \[A or mA\]        \[Qty\]       \[Value\]
  actuator\]                                                    

  **Estimated                 ---            ---            ---   **\[Value\]**
  total**                                                       
  -----------------------------------------------------------------------------

Discuss: - Battery or power supply type. - Voltage and current
requirements. - Estimated total current consumption. - Expected
operating duration, if it can be calculated or measured. - Voltage
regulation and power distribution. - Charging method and precautions. -
Whether motors and logic electronics require separate power paths.

Use datasheet values or measured values and identify which one is being
reported. Check peak motor current and power-supply ratings, not only
idle consumption.

## 6.7 Hardware Assembly Procedure

Document the actual assembly sequence.

1.  Prepare and inspect all components and tools.
2.  Construct or prepare the chassis.
3.  Mount the controller and electronic modules securely.
4.  Install sensors and actuators in their intended positions.
5.  Connect the wiring according to the circuit diagram.
6.  Inspect polarity, pin assignments, and possible short circuits.
7.  Secure loose wires and protect exposed connections.
8.  Perform an initial power test without activating hazardous movement.
9.  Test each component individually.
10. Record assembly photographs and any modifications.

Adapt the steps to the real build process. Include photographs of
important stages.

## 6.8 Hardware Safety Precautions

Describe precautions relevant to the project's electrical and mechanical
design.

-   Disconnect power before changing wiring or replacing components.
-   Verify voltage polarity and ratings before connecting modules.
-   Avoid short circuits and exposed conductive connections.
-   Keep hands, hair, and loose clothing away from moving parts.
-   Secure batteries and inspect them for damage or overheating.
-   Use suitable motor drivers and power supplies.
-   Keep the testing area clear.
-   Provide an accessible emergency stop when movement or other hazards
    require it.
-   Follow component manufacturer safety instructions.

------------------------------------------------------------------------

# 7. SOFTWARE DESIGN AND DEVELOPMENT

## 7.1 Development Environment

List the tools and platforms used to develop, upload, debug, and operate
the robot.

  -----------------------------------------------------------------------
  Software / Tool         Version                 Purpose
  ----------------------- ----------------------- -----------------------
  \[Arduino IDE / VS      \[Version\]             \[Programming /
  Code\]                                          uploading\]

  \[Python /              \[Version\]             \[Application logic\]
  MicroPython\]                                   

  \[Library / framework\] \[Version\]             \[Specific function\]

  \[Cloud / database /    \[Version / service\]   \[If applicable\]
  mobile app\]                                    
  -----------------------------------------------------------------------

Record actual versions where available. Explain if a tool is used only
during development rather than during robot operation.

## 7.2 Programming Language and Libraries

Describe: - Main programming language. - Libraries and frameworks. -
Purpose of each library. - Important functions or APIs used. - How
dependencies are installed or configured. - Any relevant license or
version information.

  Language / Library   Version       Purpose in the Project
  -------------------- ------------- ---------------------------------------------
  \[Language\]         \[Version\]   \[Main application logic\]
  \[Library\]          \[Version\]   \[Sensor / motor / communication function\]
  \[Library\]          \[Version\]   \[Additional function\]

## 7.3 Software Architecture / Module Diagram

**\[INSERT SOFTWARE MODULE DIAGRAM HERE\]**

Describe how the program is divided into logical modules.

  ------------------------------------------------------------------------
  Module            Description       Input             Output
  ----------------- ----------------- ----------------- ------------------
  Sensor Module     Reads sensor data \[Sensor values\] \[Measurements\]

  Control Module    Makes control     \[Measurements /  \[Control
                    decisions         commands\]        signals\]

  Communication     Sends / receives  \[Messages\]      \[Messages /
  Module            data                                status\]

  Actuator Module   Controls motors   \[Control         \[Actuator
                    or mechanisms     signals\]         operation\]

  \[Additional      \[Description\]   \[Input\]         \[Output\]
  module\]                                              
  ------------------------------------------------------------------------

## 7.4 Algorithm / Pseudocode

Explain the main algorithm before presenting source code.

**Pseudocode template:**

``` text
BEGIN
    Initialize controller and required modules
    Configure sensor and actuator pins
    Check system readiness

    IF initialization fails THEN
        Enter safe error state
        Report or record the error
    ELSE
        Enter standby mode
    END IF

    WHILE system is active
        Read user commands and sensor inputs
        Validate the inputs

        IF emergency stop is activated THEN
            Stop hazardous outputs
            Enter emergency state
        ELSE
            Process inputs
            Determine the required action
            Send commands to actuators
            Monitor system status
        END IF

        Handle detected errors
    END WHILE

    Stop actuators
    Shut down safely
END
```

This is a generic example only. Replace it with logic that accurately
represents the implemented robot.

## 7.5 Program Flowchart

**\[INSERT PROGRAM FLOWCHART HERE\]**

Show the sequence of program execution, including initialization, input
reading, decision branches, repeated loops, error handling, and
shutdown.

**Figure 6.** Program flowchart of \[Project Title\].

## 7.6 Source Code Explanation

Explain the most important parts of the source code. Include selected,
readable code excerpts and describe what each excerpt does.

Recommended subsections: - Initialization and configuration. - Sensor
reading and input validation. - Decision-making or control logic. -
Motor / actuator control. - Communication handling. - User interface or
feedback. - Error handling and emergency behavior.

**Code excerpt: \[Name of function or module\]**

``` text
[Insert a short, relevant code excerpt here.]
```

**Explanation:**\
\[Describe the purpose of the code, its inputs, its outputs, and how it
contributes to the robot's operation.\]

Place the complete, final, commented source code in **Appendix A**.
Remove passwords, API keys, tokens, and private credentials.

## 7.7 Communication Protocol

Describe how components exchange information.

Possible protocols include: - USB - UART / Serial - I2C - SPI - Wi-Fi -
Bluetooth - Ethernet - MQTT or HTTP, if applicable

  -----------------------------------------------------------------------
  Protocol          Connected         Purpose           Relevant Settings
                    Components                          
  ----------------- ----------------- ----------------- -----------------
  \[Protocol\]      \[Device A ↔      \[Data /          \[Baud rate,
                    Device B\]        control\]         address,
                                                        frequency, etc.\]

  -----------------------------------------------------------------------

Explain the communication direction, important configuration values, and
how connection failures are handled.

## 7.8 AI / Machine Learning / Computer Vision (If Applicable)

Complete this section only if the project actually uses AI, machine
learning, or computer vision.

Describe: - The AI or vision task. - Model, algorithm, or method used. -
Dataset source and preparation, if applicable. - Input data and expected
output. - Hardware or computing platform. - Training or inference
process. - Evaluation metrics and measured results. - Known limitations,
bias, or environmental sensitivity.

If the project does not use these technologies, state: **"Not
applicable. The project does not implement AI, machine learning, or
computer vision."**

## 7.9 User Interface / Control Application (If Applicable)

Describe the interface used to monitor or control the robot.

Include: - Interface type: buttons, mobile application, web dashboard,
serial monitor, remote controller, etc. - Available controls. - Status
information shown to the user. - Command and feedback flow. - Error or
warning messages. - User access or authentication, if applicable.

**\[INSERT SCREENSHOTS OF THE USER INTERFACE HERE\]**

**Figure 7.** User interface of \[Project Title\].

## 7.10 Error Handling, Logging, and Data Privacy

Explain how the software responds to unexpected conditions.

Discuss: - Invalid or missing sensor readings. - Communication loss. -
Controller or module initialization failure. - Motor or actuator
faults. - Low battery or power interruption. - Emergency stop
behavior. - Logs, serial messages, or stored records. - Data collected
from users or the environment. - Where data is stored and who can access
it.

Do not include private credentials or sensitive user data in the
documentation or source code.

------------------------------------------------------------------------

# 8. METHODOLOGY AND IMPLEMENTATION

## 8.1 Development Methodology

Identify the development approach used and explain why it is suitable.

Examples: - Iterative prototyping. - Waterfall development. - Agile
development. - Experimental development. - Design-build-test cycle.

Describe the actual process followed, such as requirements gathering,
design, component selection, prototype construction, programming,
integration, testing, revision, and documentation.

## 8.2 Project Development Phases

  -----------------------------------------------------------------------
  Phase             Activities        Deliverables      Completion Date
  ----------------- ----------------- ----------------- -----------------
  Planning          Define the        Approved proposal \[Date\]
                    problem and       / project plan    
                    requirements                        

  Design            Prepare diagrams  Design documents  \[Date\]
                    and                                 
                    specifications                      

  Build             Assemble hardware Working prototype \[Date\]
                    and develop       / modules         
                    software                            

  Integrate         Connect hardware  Integrated system \[Date\]
                    and software                        

  Test              Run test cases    Test report       \[Date\]
                    and fix issues                      

  Document          Prepare final     Final             \[Date\]
                    report and user   documentation     
                    guide                               
  -----------------------------------------------------------------------

Use actual dates and deliverables. If a phase is incomplete, indicate
its status rather than assigning a false completion date.

## 8.3 Step-by-Step Assembly and Implementation

Provide a chronological account of how the prototype was built and
programmed.

For each major step, state: - What was done. - Which components or tools
were used. - How the step was performed. - Any important configuration
or measurement. - The result of the step. - Problems encountered and how
they were addressed. - Supporting photographs or screenshots.

**Implementation log template:**

  --------------------------------------------------------------------------
               Step Activity       Tools /       Result /      Evidence
                                   Components    Observation   
  ----------------- -------------- ------------- ------------- -------------
                  1 \[Activity\]   \[Tools\]     \[Result\]    \[Photo /
                                                               figure\]

                  2 \[Activity\]   \[Tools\]     \[Result\]    \[Photo /
                                                               figure\]

                  3 \[Activity\]   \[Tools\]     \[Result\]    \[Photo /
                                                               figure\]
  --------------------------------------------------------------------------

## 8.4 System Integration Procedure

Explain how individual hardware and software modules were combined.

Include: 1. Verification of individual modules. 2. Connection of sensors
and actuators to the controller. 3. Installation and configuration of
software dependencies. 4. Integration of communication interfaces. 5.
Initial system startup. 6. Verification of data flow and control
signals. 7. Testing of combined functions. 8. Correction of integration
problems.

## 8.5 Calibration and Configuration

Describe how sensors, actuators, and other components were calibrated or
configured.

  -----------------------------------------------------------------------
  Component         Calibration /     Procedure         Result / Setting
                    Configuration                       
  ----------------- ----------------- ----------------- -----------------
  \[Sensor\]        \[Offset /        \[Procedure\]     \[Measured
                    threshold /                         value\]
                    range\]                             

  \[Motor\]         \[Speed /         \[Procedure\]     \[Setting\]
                    direction\]                         

  \[Controller\]    \[Pin /           \[Procedure\]     \[Setting\]
                    communication                       
                    setup\]                             
  -----------------------------------------------------------------------

Record actual settings and explain how they were selected. If no
calibration was needed, explain why.

## 8.6 Safety and Risk Management

Identify project hazards and explain how they are controlled.

  ------------------------------------------------------------------------
  Hazard / Risk      Possible Impact   Preventive        Responsible
                                       Measure           Person
  ------------------ ----------------- ----------------- -----------------
  Moving parts       Potential injury  Use guards,       \[Name / role\]
                     / damage          maintain safe     
                                       distance, and     
                                       disconnect power  
                                       before            
                                       adjustment.       

  Electrical short / Equipment damage  Check wiring,     \[Name / role\]
  incorrect wiring   / overheating     polarity, and     
                                       voltage before    
                                       power-on.         

  Battery / power    Overheating /     Use a suitably    \[Name / role\]
  issue              interruption      rated supply and  
                                       follow battery    
                                       safety            
                                       instructions.     

  Unexpected         Collision /       Clear the test    \[Name / role\]
  movement           damage            area and provide  
                                       an accessible     
                                       stop control.     

  \[Other            \[Impact\]        \[Preventive      \[Name / role\]
  project-specific                     measure\]         
  hazard\]                                               
  ------------------------------------------------------------------------

Discuss how risks were reviewed before testing and what procedures were
followed if an unsafe condition occurred.

------------------------------------------------------------------------

# 9. TESTING AND EVALUATION

## 9.1 Testing Objectives and Test Environment

State what the tests are intended to verify.

Describe: - Functions and requirements being tested. - Test location and
environmental conditions. - Hardware and software versions. -
Instruments or measurement tools used. - Test setup and safety
precautions. - Number of trials, where relevant. - Conditions that may
affect the results.

## 9.2 Testing Procedure

Explain the test process in a repeatable sequence. A reader should be
able to understand how each test was performed.

  ------------------------------------------------------------------------------
  Test ID     Feature /        Test Steps  Expected     Actual       Status
              Scenario                     Result       Result       
  ----------- ---------------- ----------- ------------ ------------ -----------
  T-01        Power-on /       \[Steps\]   \[Expected   \[Observed   \[Pass /
              initialization               behavior\]   behavior\]   Fail\]

  T-02        Sensor detection \[Steps\]   \[Expected   \[Observed   \[Pass /
                                           behavior\]   behavior\]   Fail\]

  T-03        Movement /       \[Steps\]   \[Expected   \[Observed   \[Pass /
              actuator                     behavior\]   behavior\]   Fail\]

  T-04        Wireless / voice \[Steps\]   \[Expected   \[Observed   \[Pass /
              / AI feature                 behavior\]   behavior\]   Fail /
                                                                     N/A\]

  T-05        Emergency stop / \[Steps\]   \[Expected   \[Observed   \[Pass /
              safe state                   behavior\]   behavior\]   Fail\]
  ------------------------------------------------------------------------------

Use **N/A** when a test does not apply. Record actual observations
rather than copying the expected result.

## 9.3 Performance Evaluation

Select metrics relevant to the robot's purpose.

  -----------------------------------------------------------------------
  Metric            Target / Criteria Observed Result   Evidence / Notes
  ----------------- ----------------- ----------------- -----------------
  Detection         \[Target\]        \[Measured        \[Trials /
  accuracy                            result\]          evidence\]

  Response time     \[Target\]        \[Measured        \[Measurement
                                      result\]          method\]

  Operating         \[Target\]        \[Measured        \[Battery / test
  duration                            result\]          conditions\]

  Connection        \[Target\]        \[Measured        \[Connection
  reliability                         result\]          tests\]

  Task completion   \[Target\]        \[Measured        \[Successful
  rate                                result\]          trials / total
                                                        trials\]
  -----------------------------------------------------------------------

Define each metric and its calculation method. For example:

**Task completion rate**

\[ `\text{Task Completion Rate}`{=tex} =
`\frac{\text{Successful Tasks}}{\text{Total Tasks}}`{=tex}
`\times 100`{=tex} \]

Report the number of trials and conditions. Do not report a percentage
without showing how it was obtained.

## 9.4 User Acceptance / Feedback (If Applicable)

Describe how users evaluated the robot.

Include: - Number and type of participants. - Evaluation method or
questionnaire. - Criteria such as ease of use, usefulness, clarity, and
reliability. - Summary of responses. - Suggestions or concerns raised by
participants.

Do not identify participants by private information without permission.
If no user evaluation was conducted, state that clearly.

## 9.5 Defects, Troubleshooting, and Corrective Actions

Document problems encountered during development or testing.

  Issue         Possible Cause   Action Taken     Outcome
  ------------- ---------------- ---------------- ------------------------
  \[Issue 1\]   \[Cause\]        \[Correction\]   \[Resolved / pending\]
  \[Issue 2\]   \[Cause\]        \[Correction\]   \[Resolved / pending\]

Explain how each issue was diagnosed. If the cause is uncertain, label
it as a possible cause rather than a confirmed cause.

------------------------------------------------------------------------

# 10. RESULTS AND DISCUSSION

## 10.1 Final Prototype Description

Describe the actual prototype at the end of the project.

Discuss: - Physical appearance and construction. - Hardware and software
installed. - Functions successfully implemented. - Operating modes
available. - Current operating condition. - Differences between the
original plan and final prototype.

Clearly distinguish completed features from planned or partially
implemented features.

## 10.2 Actual Project Output

Insert clear photographs of the completed prototype and important
operating states.

**\[INSERT FRONT VIEW PHOTO HERE\]**\
**Figure 8.** Front view of the completed robot.

**\[INSERT SIDE / TOP VIEW PHOTO HERE\]**\
**Figure 9.** \[Side / top\] view of the completed robot.

**\[INSERT ROBOT IN OPERATION HERE\]**\
**Figure 10.** Robot performing \[specific task\].

Use genuine project photographs. Captions should identify what is shown
and, where useful, the date or test condition.

## 10.3 Summary of Test Results

Summarize the outcomes of the tests in Section 9.

  Test ID   Feature Tested   Result              Status            Remarks
  --------- ---------------- ------------------- ----------------- -----------
  T-01      \[Feature\]      \[Actual result\]   \[Pass / Fail\]   \[Notes\]
  T-02      \[Feature\]      \[Actual result\]   \[Pass / Fail\]   \[Notes\]
  T-03      \[Feature\]      \[Actual result\]   \[Pass / Fail\]   \[Notes\]

Include totals where useful, such as the number of tests passed, failed,
and not applicable.

## 10.4 Discussion of Findings

Interpret the test results rather than simply repeating the table.

Discuss: - Whether the robot performed as expected. - Which requirements
were satisfied. - Which metrics met or did not meet their targets. -
Factors that affected performance. - Differences between expected and
observed behavior. - Reliability across repeated trials. - Technical
reasons for failures or limitations. - How the findings relate to the
project's objectives and related literature.

Support conclusions with actual test evidence.

## 10.5 Objectives Achieved and Not Yet Achieved

  -----------------------------------------------------------------------
  Specific          Evidence / Result Status            Explanation
  Objective                                             
  ----------------- ----------------- ----------------- -----------------
  \[Objective 1\]   \[Test, output,   \[Achieved /      \[Explanation\]
                    or document\]     Partially         
                                      achieved / Not    
                                      achieved\]        

  \[Objective 2\]   \[Evidence\]      \[Status\]        \[Explanation\]

  \[Objective 3\]   \[Evidence\]      \[Status\]        \[Explanation\]
  -----------------------------------------------------------------------

Do not mark an objective as achieved merely because the related feature
was planned or partially coded.

## 10.6 Challenges Encountered and Lessons Learned

Describe the major technical, operational, and project-management
challenges.

For each challenge, explain: - What happened. - Why it happened, if
known. - How the team responded. - Whether the issue was resolved. -
What the team learned. - What could be done differently in a future
version.

------------------------------------------------------------------------

# 11. PROJECT MANAGEMENT

## 11.1 Team Roles and Responsibilities

  -----------------------------------------------------------------------
  Team Member       Role              Assigned Tasks    Contribution /
                                                        Evidence
  ----------------- ----------------- ----------------- -----------------
  \[Name\]          Project Leader    \[Planning,       \[Evidence\]
                                      coordination,     
                                      integration\]     

  \[Name\]          Hardware          \[Circuit,        \[Evidence\]
                    Developer         assembly,         
                                      component         
                                      testing\]         

  \[Name\]          Software          \[Programming,    \[Evidence\]
                    Developer         debugging,        
                                      control logic\]   

  \[Name\]          Documentation /   \[Testing,        \[Evidence\]
                    Tester            records, report   
                                      preparation\]     
  -----------------------------------------------------------------------

If a team member has multiple roles, list the actual responsibilities.
Describe contributions accurately.

## 11.2 Work Plan / Gantt Schedule

Mark the weeks or dates when each activity was planned or completed.

  Activity               Week 1   Week 2   Week 3   Week 4   Week 5   Week 6
  ---------------------- -------- -------- -------- -------- -------- --------
  Planning               \[ \]                                        
  Research and design             \[ \]    \[ \]                      
  Hardware assembly                        \[ \]    \[ \]             
  Programming                              \[ \]    \[ \]    \[ \]    
  Testing and revision                              \[ \]    \[ \]    
  Documentation                                              \[ \]    \[ \]

Replace the sample schedule with the team's actual timeline. Explain
significant delays or changes.

## 11.3 Project Budget

  Item                      Quantity   Unit Cost (₱)           Subtotal (₱)
  ----------------------- ---------- --------------- ----------------------
  \[Component 1\]            \[Qty\]      \[Amount\]             \[Amount\]
  \[Component 2\]            \[Qty\]      \[Amount\]             \[Amount\]
  \[Materials / other\]      \[Qty\]      \[Amount\]             \[Amount\]
  **TOTAL**                                            **\[Total amount\]**

Calculate each subtotal as quantity multiplied by unit cost. Include
relevant materials, shipping, replacement parts, and other project
expenses where applicable. State whether prices are estimated or actual.

## 11.4 Resource and Procurement Notes

Explain: - Where components and materials were obtained. - Why
particular components or suppliers were selected. - Availability or
delivery issues. - Borrowed, donated, or reused equipment. - Tools and
facilities used. - Substitutions made because of budget or
availability. - Receipts or purchase records retained as evidence.

------------------------------------------------------------------------

# 12. CONCLUSION AND RECOMMENDATIONS

## 12.1 Conclusion

Summarize the project based on its objectives, implementation, and
actual results.

Address: - What was designed and developed. - Which functions were
implemented. - Whether the general and specific objectives were
achieved. - What the test results demonstrate. - The project's most
important limitations. - The overall outcome of the development effort.

The conclusion should be based on evidence presented in the report. Do
not introduce new test results or unsupported claims.

## 12.2 Recommendations for Improvement

Recommend practical changes based on observed limitations and testing.

Examples may include: - Improving sensor placement or calibration. -
Strengthening the chassis or component mounting. - Improving power
efficiency or battery capacity. - Enhancing software reliability and
error handling. - Improving the user interface. - Expanding the number
or variety of test conditions.

Explain why each recommendation is useful.

## 12.3 Future Enhancements

List features or improvements that may be considered in future versions
but are not part of the current completed system.

  -----------------------------------------------------------------------
  Proposed Enhancement    Expected Benefit        Requirements /
                                                  Considerations
  ----------------------- ----------------------- -----------------------
  \[Enhancement 1\]       \[Benefit\]             \[Hardware, software,
                                                  cost, or safety needs\]

  \[Enhancement 2\]       \[Benefit\]             \[Requirements\]
  -----------------------------------------------------------------------

Do not describe future enhancements as existing capabilities.

## 12.4 Maintenance and Support Plan

Explain how the robot should be maintained after development.

Include: - Regular inspection of wiring and connections. - Cleaning and
mechanical inspection. - Battery charging and storage. - Sensor and
actuator checks. - Software backup and version records. - Replacement of
damaged components. - Troubleshooting and maintenance records. -
Responsible person or team.

Provide a maintenance schedule if appropriate.

  -----------------------------------------------------------------------
  Maintenance       Frequency         Responsible       Record / Evidence
  Activity                            Person            
  ----------------- ----------------- ----------------- -----------------
  Inspect wiring    \[Frequency\]     \[Person\]        \[Checklist\]
  and connections                                       

  Check battery     \[Frequency\]     \[Person\]        \[Record\]
  condition                                             

  Clean and inspect \[Frequency\]     \[Person\]        \[Record\]
  moving parts                                          

  Review software   \[Frequency\]     \[Person\]        \[Version /
  and backups                                           backup\]
  -----------------------------------------------------------------------

------------------------------------------------------------------------

# 13. REFERENCES

List every source cited in the documentation using the citation style
required by the instructor, such as **APA 7th edition**.

Include relevant details: - Author or organization. - Publication
date. - Title. - Journal, publisher, or website. - DOI or working URL,
when available.

**Reference format examples (replace with real source details):**

-   \[Author, A. A. (Year). Title of article. *Journal Name,
    volume*(issue), pages. DOI\]
-   \[Organization. (Year). *Title of technical documentation*. URL\]
-   \[Manufacturer. (Year). *Component datasheet / product
    documentation*. URL\]

Check that: 1. Every in-text citation has a matching reference entry. 2.
Every reference listed is actually cited in the report, unless the
instructor asks for a bibliography. 3. Author names, dates, titles, and
URLs are accurate. 4. Sources are credible and relevant. 5. Datasheets
and official documentation are used for component specifications.

------------------------------------------------------------------------

# 14. APPENDICES

Appendices contain supporting materials that are useful for verification
but too detailed to place in the main discussion. Label and refer to
each appendix in the relevant section of the report.

## Appendix A -- Complete Source Code

Paste or attach the final, commented source code.

Include: - Main program file. - Supporting modules or libraries created
by the team. - Relevant configuration files. - Instructions for
compiling or uploading the code. - Software version information, if
needed.

**Security note:** Remove passwords, API keys, tokens, Wi-Fi
credentials, and private credentials before submission.

**\[INSERT SOURCE CODE OR REPOSITORY REFERENCE HERE\]**

## Appendix B -- Circuit and Wiring Diagrams

Insert clear, labeled circuit diagrams and connection references.

Include: - Complete circuit diagram. - Pin assignment reference. - Power
distribution diagram. - Any separate module wiring diagrams.

**\[INSERT DIAGRAMS HERE\]**

## Appendix C -- Hardware and Assembly Photographs

Add genuine photographs of: - Individual components. - Chassis or
mechanical construction. - Wiring and electronic assembly. -
Intermediate prototype stages. - Completed prototype. - Robot during
operation.

Include a caption and date for each photograph.

**\[INSERT PHOTOGRAPHS HERE\]**

## Appendix D -- Test Evidence and Raw Data

Attach supporting records such as: - Test logs. - Measurement sheets. -
Sensor readings. - Screenshots. - Trial records. - Performance
calculations. - User evaluation summaries, if applicable.

**\[INSERT TEST EVIDENCE HERE\]**

## Appendix E -- User Manual

Provide instructions for safe setup, startup, normal operation,
shutdown, charging, and basic troubleshooting.

### E.1 Product / Robot Name and Intended Use

**Robot name:** \[Name\]\
**Intended use:** \[Describe the intended task and user.\]

### E.2 Required Components and Setup

List the items required before operation and explain how to prepare the
robot.

1.  \[Required item / component.\]
2.  \[Connection or setup step.\]
3.  \[Pre-operation check.\]

### E.3 Safe Operating Environment and Warnings

Describe the permitted operating environment and important safety
warnings.

-   \[Environmental requirement.\]
-   \[Moving-part warning.\]
-   \[Electrical / battery warning.\]
-   \[Other project-specific warning.\]

### E.4 Startup Procedure

1.  Inspect the robot for visible damage.
2.  Verify that wiring and power connections are secure.
3.  Place the robot in the designated operating area.
4.  Turn on the power using \[switch / procedure\].
5.  Wait for initialization to finish.
6.  Confirm that the robot indicates readiness.
7.  Begin operation only when the area is safe.

Replace these generic steps with the actual startup procedure.

### E.5 Operating Instructions / Controls

  Control / Interface    Action            Expected Robot Response
  ---------------------- ----------------- -------------------------
  \[Button / command\]   \[User action\]   \[Robot response\]
  \[Button / command\]   \[User action\]   \[Robot response\]

Explain normal operation, mode selection, status indicators, and how to
stop the robot.

### E.6 Shutdown and Storage

Explain how to stop the robot, deactivate outputs, disconnect or switch
off power, charge or store the battery, and keep the device safe between
uses.

### E.7 Troubleshooting Guide

  Problem / Indicator   Possible Cause       Suggested Safe Action
  --------------------- -------------------- -----------------------
  \[Problem\]           \[Possible cause\]   \[Safe action\]
  \[Problem\]           \[Possible cause\]   \[Safe action\]

Do not instruct users to perform unsafe electrical or mechanical
repairs. Recommend qualified assistance where necessary.

## Appendix F -- Meeting and Progress Records

Include: - Dated meeting notes. - Attendance or participation records,
if required. - Task assignments and progress updates. - Adviser or
instructor feedback. - Decisions and changes to the project plan.

**\[INSERT MEETING / PROGRESS RECORDS HERE\]**

## Appendix G -- Additional Drawings / Supporting Documents

Add other relevant materials, such as: - CAD drawings. - Component
datasheets. - Product manuals. - Additional flowcharts. - Permissions or
approvals. - Procurement records. - Other supporting technical
documents.

**\[INSERT ADDITIONAL MATERIALS HERE\]**

------------------------------------------------------------------------

# FINAL DOCUMENTATION CHECKLIST

Before submitting the report, verify the following:

## Content and Accuracy

-   [ ] Project title, institution, course, authors, and adviser details
    are correct.
-   [ ] The project overview clearly explains the robot and its purpose.
-   [ ] The problem statement and objectives are consistent.
-   [ ] Scope, limitations, and assumptions are clearly identified.
-   [ ] Related literature and existing systems are relevant and
    properly cited.
-   [ ] Functional and non-functional requirements are testable.
-   [ ] Diagrams match the actual design and prototype.
-   [ ] Hardware specifications are verified against datasheets.
-   [ ] Wiring and pin assignments match the physical connections.
-   [ ] Software descriptions match the final program.
-   [ ] Implementation steps reflect the actual work performed.
-   [ ] Test procedures and actual results are recorded honestly.
-   [ ] Conclusions are supported by the results.
-   [ ] Achieved and unachieved objectives are identified accurately.

## Evidence and Appendices

-   [ ] System block diagram is included.
-   [ ] System architecture diagram is included.
-   [ ] Operational and program flowcharts are included.
-   [ ] Circuit / wiring diagram is included.
-   [ ] Prototype photographs have captions.
-   [ ] Test evidence and raw data are attached.
-   [ ] Complete source code is included or referenced.
-   [ ] User manual is complete, if required.
-   [ ] No passwords, API keys, or private credentials are exposed.

## Formatting and Submission

-   [ ] Headings and section numbering are consistent.
-   [ ] Tables are readable and properly labeled.
-   [ ] Figures have numbers and captions.
-   [ ] Abbreviations and technical terms are defined.
-   [ ] In-text citations and reference entries match.
-   [ ] Spelling, grammar, and technical terminology are checked.
-   [ ] Placeholder text and unused instructions are removed.
-   [ ] The final document follows the instructor's submission
    requirements.

------------------------------------------------------------------------

**END OF ROBOTICS PROJECT DOCUMENTATION TEMPLATE**
