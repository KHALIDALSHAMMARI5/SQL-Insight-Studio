
/* =====================================================
   1. Create New Database
   ===================================================== */
CREATE DATABASE Employees_DB;
GO

USE Employees_DB;
GO

/* =====================================================
   2. Create Core Tables
   ===================================================== */

CREATE TABLE Departments
(
    DepartmentID INT IDENTITY(1,1) PRIMARY KEY,
    DepartmentName NVARCHAR(100) NOT NULL UNIQUE,
    Location NVARCHAR(100),
    Budget DECIMAL(18,2)
);

CREATE TABLE Jobs
(
    JobID INT IDENTITY(1,1) PRIMARY KEY,
    JobTitle NVARCHAR(100) NOT NULL,
    MinSalary DECIMAL(10,2),
    MaxSalary DECIMAL(10,2)
);

CREATE TABLE Employees
(
    EmployeeID INT IDENTITY(1001,1) PRIMARY KEY,
    FirstName NVARCHAR(50) NOT NULL,
    LastName NVARCHAR(50) NOT NULL,
    BirthDate DATE,
    HireDate DATE NOT NULL,
    Email NVARCHAR(150) UNIQUE,
    PhoneNumber NVARCHAR(20),
    City NVARCHAR(100),
    Country NVARCHAR(100),
    DepartmentID INT,
    JobID INT,
    ManagerID INT NULL,
    BasicSalary DECIMAL(10,2),
    EmploymentStatus NVARCHAR(20) DEFAULT 'Active' CHECK (EmploymentStatus IN ('Active','Resigned','Vacation','Suspended'))
);

CREATE TABLE Payroll
(
    PayrollID INT IDENTITY PRIMARY KEY,
    EmployeeID INT NOT NULL,
    PayrollMonth INT,
    PayrollYear INT,
    BasicSalary DECIMAL(10,2),
    HousingAllowance DECIMAL(10,2),
    TransportationAllowance DECIMAL(10,2),
    Bonus DECIMAL(10,2),
    Deduction DECIMAL(10,2),
    NetSalary DECIMAL(10,2)
);

CREATE TABLE Attendance
(
    AttendanceID INT IDENTITY PRIMARY KEY,
    EmployeeID INT,
    AttendanceDate DATE,
    CheckIn TIME,
    CheckOut TIME,
    LateMinutes INT,
    Status NVARCHAR(20)
);

CREATE TABLE LeaveTypes
(
    LeaveTypeID INT IDENTITY PRIMARY KEY,
    LeaveTypeName NVARCHAR(50)
);

CREATE TABLE EmployeeLeaves
(
    LeaveID INT IDENTITY PRIMARY KEY,
    EmployeeID INT,
    LeaveTypeID INT,
    StartDate DATE,
    EndDate DATE,
    Reason NVARCHAR(200),
    ApprovalStatus NVARCHAR(20)
);

CREATE TABLE TrainingCourses
(
    CourseID INT IDENTITY PRIMARY KEY,
    CourseName NVARCHAR(100),
    Provider NVARCHAR(100),
    DurationDays INT,
    Cost DECIMAL(10,2)
);

CREATE TABLE EmployeeTraining
(
    TrainingID INT IDENTITY PRIMARY KEY,
    EmployeeID INT,
    CourseID INT,
    TrainingDate DATE,
    Score DECIMAL(5,2),
    Result NVARCHAR(20)
);

CREATE TABLE Projects
(
    ProjectID INT IDENTITY PRIMARY KEY,
    ProjectName NVARCHAR(150),
    StartDate DATE,
    EndDate DATE,
    Budget DECIMAL(18,2),
    Status NVARCHAR(30)
);

CREATE TABLE EmployeeProjects
(
    EmployeeProjectID INT IDENTITY PRIMARY KEY,
    EmployeeID INT,
    ProjectID INT,
    RoleName NVARCHAR(100),
    AssignedDate DATE
);

CREATE TABLE PerformanceReviews
(
    ReviewID INT IDENTITY PRIMARY KEY,
    EmployeeID INT,
    ReviewDate DATE,
    KPI DECIMAL(5,2),
    Rating DECIMAL(3,2),
    Comments NVARCHAR(300)
);

CREATE TABLE Assets
(
    AssetID INT IDENTITY PRIMARY KEY,
    AssetName NVARCHAR(100),
    SerialNumber NVARCHAR(100),
    PurchaseDate DATE,
    AssetStatus NVARCHAR(20)
);

CREATE TABLE EmployeeAssets
(
    EmployeeAssetID INT IDENTITY PRIMARY KEY,
    EmployeeID INT,
    AssetID INT,
    AssignedDate DATE,
    ReturnedDate DATE NULL
);
GO

/* =====================================================
   3. Insert Static Reference Data
   ===================================================== */

INSERT INTO Departments (DepartmentName, Location, Budget)
VALUES
('Executive Management','Riyadh',5000000),
('Human Resources','Riyadh',1200000),
('Information Technology','Riyadh',3500000),
('Finance','Riyadh',2500000),
('Accounting','Jeddah',1800000),
('Sales','Jeddah',4000000),
('Marketing','Riyadh',2200000),
('Procurement','Dammam',1500000),
('Operations','Dammam',5000000),
('Customer Service','Jeddah',1600000),
('Quality Assurance','Riyadh',1400000),
('Cyber Security','Riyadh',2800000);

INSERT INTO Jobs (JobTitle, MinSalary, MaxSalary)
VALUES
('Chief Executive Officer',40000,80000),
('Chief Financial Officer',30000,60000),
('HR Manager',18000,30000),
('HR Specialist',9000,18000),
('IT Manager',20000,35000),
('Business Analyst',12000,22000),
('Data Analyst',11000,21000),
('Software Engineer',13000,25000),
('Database Administrator',14000,26000),
('Network Engineer',12000,24000),
('Cyber Security Analyst',15000,28000),
('Finance Manager',18000,32000),
('Accountant',9000,18000),
('Financial Analyst',12000,22000),
('Sales Manager',18000,35000),
('Sales Executive',8000,20000),
('Marketing Specialist',9000,19000),
('Procurement Officer',9000,17000),
('Operations Supervisor',10000,22000),
('Customer Service Representative',6000,14000);

INSERT INTO LeaveTypes (LeaveTypeName)
VALUES
('Annual Leave'),
('Sick Leave'),
('Emergency Leave'),
('Unpaid Leave');

INSERT INTO TrainingCourses (CourseName, Provider, DurationDays, Cost)
VALUES
('SQL Server Fundamentals','Microsoft',5,2500),
('Advanced SQL','Microsoft',7,3500),
('Python for Data Analysis','Coursera',10,4200),
('Power BI Essentials','Microsoft',4,2200),
('Advanced Excel','Microsoft',3,1800),
('Project Management Professional (PMP)','PMI',15,8500),
('Agile and Scrum','Scrum.org',3,2500),
('Leadership Skills','Udemy',2,1200),
('Communication Skills','Udemy',2,900),
('Cyber Security Awareness','Cisco',2,1500),
('Cloud Computing Fundamentals','AWS',5,3000),
('Data Governance','Microsoft',4,2800),
('Business Analysis Fundamentals','IIBA',5,3200),
('Financial Modeling with Excel','Udemy',4,2100),
('HR Analytics','Coursera',5,2600),
('Customer Service Excellence','Udemy',2,1000),
('Negotiation Skills','Udemy',2,1100),
('Time Management','Udemy',1,500),
('Presentation Skills','Udemy',2,800),
('Database Performance Tuning','Microsoft',5,4000);

INSERT INTO Projects (ProjectName, StartDate, EndDate, Budget, Status)
VALUES
('ERP Implementation','2025-01-01','2026-12-31',2500000,'In Progress'),
('CRM Upgrade','2025-03-01','2026-03-31',1200000,'In Progress'),
('Data Warehouse Project','2025-05-01','2026-05-31',1800000,'In Progress'),
('AI Traffic Monitoring','2025-02-15','2026-08-30',3200000,'In Progress'),
('HR Digital Transformation','2025-04-01','2026-01-31',950000,'In Progress'),
('Cyber Security Enhancement','2025-06-01','2026-06-30',2100000,'In Progress'),
('Cloud Migration','2025-07-01','2026-12-31',2700000,'Planned'),
('Customer Portal Development','2025-08-01','2026-09-30',1500000,'Planned'),
('Mobile Application Development','2025-09-01','2026-11-30',2300000,'Planned'),
('Network Infrastructure Upgrade','2025-01-15','2025-12-15',1700000,'Completed'),
('Sales Analytics Platform','2025-02-01','2025-10-31',900000,'Completed'),
('Finance Automation System','2025-03-15','2025-12-31',1300000,'In Progress'),
('Quality Management System','2025-04-20','2026-02-28',800000,'In Progress'),
('Supplier Management Portal','2025-05-10','2026-04-30',1100000,'Planned'),
('Employee Self-Service Portal','2025-06-15','2026-03-31',1400000,'Planned');
GO

/* =====================================================
   4. Generate Employee Records
   ===================================================== */
DECLARE @i INT = 1;

WHILE @i <= 50
BEGIN
    INSERT INTO Employees
    (
        FirstName, LastName, BirthDate, HireDate, Email,
        PhoneNumber, City, Country, DepartmentID, JobID, ManagerID,
        BasicSalary, EmploymentStatus
    )
    VALUES
    (
        CHOOSE(((@i-1)%10)+1, 'John','Michael','David','James','Robert','William','Daniel','Joseph','Thomas','Christopher'),
        CHOOSE(((@i-1)%10)+1, 'Smith','Johnson','Brown','Davis','Wilson','Miller','Moore','Taylor','Anderson','Thomas'),
        DATEADD(YEAR,-(22+(@i%18)),GETDATE()),
        DATEADD(DAY,-(@i*45),GETDATE()),
        LOWER(CHOOSE(((@i-1)%10)+1, 'John','Michael','David','James','Robert','William','Daniel','Joseph','Thomas','Christopher') + CAST(@i AS VARCHAR) + '@company.com'),
        '05'+RIGHT('00000000'+CAST(10000000+@i AS VARCHAR),8),
        CHOOSE(((@i-1)%8)+1, 'Riyadh','Jeddah','Dammam','Khobar','Makkah','Madinah','Abha','Tabuk'),
        'Saudi Arabia',
        ((@i-1)%12)+1,
        ((@i-1)%20)+1,
        CASE 
            WHEN @i <= 5 THEN NULL 
            ELSE 1000 + (((@i - 1) % 5) + 1) 
        END,
        5000+((@i-1)%10)*750,
        'Active'
    );
    SET @i = @i + 1;
END;
GO

/* =====================================================
   5. Generate Remaining Operations & Dummy Data
   ===================================================== */

-- Payroll Data
DECLARE @EmployeeID INT = 1001;
WHILE @EmployeeID <= 1050
BEGIN
    DECLARE @Month INT = 1;
    WHILE @Month <= 4
    BEGIN
        DECLARE @BasicSalary DECIMAL(10,2), @Housing DECIMAL(10,2), @Transport DECIMAL(10,2), @Bonus DECIMAL(10,2), @Deduction DECIMAL(10,2);
        SELECT @BasicSalary = BasicSalary FROM Employees WHERE EmployeeID = @EmployeeID;
        
        SET @Housing = @BasicSalary * 0.25;
        SET @Transport = 800;
        SET @Bonus = (ABS(CHECKSUM(NEWID())) % 1501);
        SET @Deduction = (ABS(CHECKSUM(NEWID())) % 601);

        INSERT INTO Payroll (EmployeeID, PayrollMonth, PayrollYear, BasicSalary, HousingAllowance, TransportationAllowance, Bonus, Deduction, NetSalary)
        VALUES (@EmployeeID, @Month, 2025, @BasicSalary, @Housing, @Transport, @Bonus, @Deduction, (@BasicSalary + @Housing + @Transport + @Bonus - @Deduction));

        SET @Month = @Month + 1;
    END
    SET @EmployeeID = @EmployeeID + 1;
END
GO

-- Attendance Data
DECLARE @Counter1 INT = 1;
WHILE @Counter1 <= 200
BEGIN
    INSERT INTO Attendance (EmployeeID, AttendanceDate, CheckIn, CheckOut, LateMinutes, Status)
    VALUES (
        1000 + ((@Counter1 - 1) % 50) + 1,
        DATEADD(DAY, -((@Counter1 - 1) % 30), GETDATE()),
        TIMEFROMPARTS(7 + (ABS(CHECKSUM(NEWID())) % 2), ABS(CHECKSUM(NEWID())) % 60, 0,0,0),
        TIMEFROMPARTS(16 + (ABS(CHECKSUM(NEWID())) % 3), ABS(CHECKSUM(NEWID())) % 60, 0,0,0),
        ABS(CHECKSUM(NEWID())) % 31,
        CHOOSE((ABS(CHECKSUM(NEWID())) % 4) + 1, 'Present','Late','Remote','Absent')
    );
    SET @Counter1 = @Counter1 + 1;
END
GO

-- Leave Data
DECLARE @Counter2 INT = 1;
WHILE @Counter2 <= 100
BEGIN
    DECLARE @LeaveTypeID INT = ((@Counter2 - 1) % 4) + 1;
    DECLARE @StartDate DATE = DATEADD(DAY, -(ABS(CHECKSUM(NEWID())) % 365), GETDATE());
    DECLARE @Days INT = (ABS(CHECKSUM(NEWID())) % 10) + 1;

    INSERT INTO EmployeeLeaves (EmployeeID, LeaveTypeID, StartDate, EndDate, Reason, ApprovalStatus)
    VALUES (
        1000 + ((@Counter2 - 1) % 50) + 1,
        @LeaveTypeID,
        @StartDate,
        DATEADD(DAY, @Days, @StartDate),
        CHOOSE(@LeaveTypeID, 'Annual vacation','Medical leave','Family emergency','Personal leave'),
        CHOOSE((ABS(CHECKSUM(NEWID())) % 3) + 1, 'Approved','Pending','Rejected')
    );
    SET @Counter2 = @Counter2 + 1;
END
GO

-- Training Data
DECLARE @Counter3 INT = 1;
WHILE @Counter3 <= 150
BEGIN
    DECLARE @Score DECIMAL(5,2) = 60 + (ABS(CHECKSUM(NEWID())) % 41);
    INSERT INTO EmployeeTraining (EmployeeID, CourseID, TrainingDate, Score, Result)
    VALUES (
        1000 + ((@Counter3 - 1) % 50) + 1,
        ((@Counter3 - 1) % 20) + 1,
        DATEADD(DAY,-(ABS(CHECKSUM(NEWID())) % 730),GETDATE()),
        @Score,
        CASE WHEN @Score >= 70 THEN 'Pass' ELSE 'Fail' END
    );
    SET @Counter3 = @Counter3 + 1;
END
GO

-- Project Data
DECLARE @Counter4 INT = 1;
WHILE @Counter4 <= 80
BEGIN
    INSERT INTO EmployeeProjects (EmployeeID, ProjectID, RoleName, AssignedDate)
    VALUES (
        1000 + ((@Counter4 - 1) % 50) + 1,
        ((@Counter4 - 1) % 15) + 1,
        CHOOSE(((@Counter4 - 1) % 6) + 1, 'Project Manager','Business Analyst','Software Engineer','QA Engineer','Database Administrator','Team Member'),
        DATEADD(DAY,-(ABS(CHECKSUM(NEWID())) % 365),GETDATE())
    );
    SET @Counter4 = @Counter4 + 1;
END
GO

-- Performance Reviews Data
DECLARE @Counter5 INT = 1;
WHILE @Counter5 <= 100
BEGIN
    INSERT INTO PerformanceReviews (EmployeeID, ReviewDate, KPI, Rating, Comments)
    VALUES (
        1000 + ((@Counter5 - 1) % 50) + 1,
        DATEADD(DAY,-(ABS(CHECKSUM(NEWID())) % 365),GETDATE()),
        70 + (ABS(CHECKSUM(NEWID())) % 31),
        CAST((3 + RAND(CHECKSUM(NEWID())) * 2) AS DECIMAL(3,2)),
        CHOOSE(((@Counter5 - 1) % 5) + 1, 'Excellent performance','Very good performance','Meets expectations','Needs improvement','Outstanding contribution')
    );
    SET @Counter5 = @Counter5 + 1;
END
GO

-- Assets Data
DECLARE @Counter6 INT = 1;
WHILE @Counter6 <= 75
BEGIN
    INSERT INTO Assets (AssetName, SerialNumber, PurchaseDate, AssetStatus)
    VALUES (
        CHOOSE(((@Counter6-1)%10)+1, 'Laptop','Monitor','Keyboard','Mouse','Headset','Docking Station','Printer','Mobile Phone','Tablet','Access Card'),
        'SN-' + RIGHT('00000'+CAST(@Counter6 AS VARCHAR(5)),5),
        DATEADD(DAY,-(ABS(CHECKSUM(NEWID()))%1000),GETDATE()),
        CHOOSE(((@Counter6-1)%4)+1, 'In Use','Available','Maintenance','Retired')
    );
    SET @Counter6 = @Counter6 + 1;
END
GO

-- Employee Assets Data
DECLARE @Counter7 INT = 1;
WHILE @Counter7 <= 60
BEGIN
    INSERT INTO EmployeeAssets (EmployeeID, AssetID, AssignedDate, ReturnedDate)
    VALUES (
        1000 + ((@Counter7-1)%50)+1,
        @Counter7,
        DATEADD(DAY,-(ABS(CHECKSUM(NEWID()))%300),GETDATE()),
        CASE WHEN @Counter7 % 5 = 0 THEN DATEADD(DAY,-(ABS(CHECKSUM(NEWID()))%50),GETDATE()) ELSE NULL END
    );
    SET @Counter7 = @Counter7 + 1;
END
GO

/* =====================================================
   6. Establish Foreign Key Relations
   ===================================================== */
ALTER TABLE Employees ADD CONSTRAINT FK_Employees_Departments FOREIGN KEY (DepartmentID) REFERENCES Departments(DepartmentID);
ALTER TABLE Employees ADD CONSTRAINT FK_Employees_Jobs FOREIGN KEY (JobID) REFERENCES Jobs(JobID);
ALTER TABLE Employees ADD CONSTRAINT FK_Employees_Manager FOREIGN KEY (ManagerID) REFERENCES Employees(EmployeeID);

ALTER TABLE Payroll ADD CONSTRAINT FK_Payroll_Employees FOREIGN KEY (EmployeeID) REFERENCES Employees(EmployeeID);
ALTER TABLE Attendance ADD CONSTRAINT FK_Attendance_Employees FOREIGN KEY (EmployeeID) REFERENCES Employees(EmployeeID);

ALTER TABLE EmployeeLeaves ADD CONSTRAINT FK_Leaves_Employees FOREIGN KEY (EmployeeID) REFERENCES Employees(EmployeeID);
ALTER TABLE EmployeeLeaves ADD CONSTRAINT FK_Leaves_Types FOREIGN KEY (LeaveTypeID) REFERENCES LeaveTypes(LeaveTypeID);

ALTER TABLE EmployeeTraining ADD CONSTRAINT FK_Training_Employees FOREIGN KEY (EmployeeID) REFERENCES Employees(EmployeeID);
ALTER TABLE EmployeeTraining ADD CONSTRAINT FK_Training_Courses FOREIGN KEY (CourseID) REFERENCES TrainingCourses(CourseID);

ALTER TABLE EmployeeProjects ADD CONSTRAINT FK_Project_Employees FOREIGN KEY (EmployeeID) REFERENCES Employees(EmployeeID);
ALTER TABLE EmployeeProjects ADD CONSTRAINT FK_Project_Projects FOREIGN KEY (ProjectID) REFERENCES Projects(ProjectID);

ALTER TABLE PerformanceReviews ADD CONSTRAINT FK_Reviews_Employees FOREIGN KEY (EmployeeID) REFERENCES Employees(EmployeeID);

ALTER TABLE EmployeeAssets ADD CONSTRAINT FK_EmployeeAssets_Employees FOREIGN KEY (EmployeeID) REFERENCES Employees(EmployeeID);
ALTER TABLE EmployeeAssets ADD CONSTRAINT FK_EmployeeAssets_Assets FOREIGN KEY (AssetID) REFERENCES Assets(AssetID);
GO

/* =====================================================
   7. Create Views, Stored Procedures, and Triggers
   ===================================================== */

CREATE VIEW vwEmployeeDetails
AS
SELECT e.EmployeeID, e.FirstName + ' ' + e.LastName AS FullName, j.JobTitle, d.DepartmentName, e.City, e.Country, e.BasicSalary, e.HireDate, e.Email, e.PhoneNumber, e.EmploymentStatus
FROM Employees e
JOIN Departments d ON e.DepartmentID = d.DepartmentID
JOIN Jobs j ON e.JobID = j.JobID;
GO

CREATE PROCEDURE SearchEmployee @Name NVARCHAR(50)
AS
BEGIN
    SELECT e.EmployeeID, e.FirstName, e.LastName, d.DepartmentName, j.JobTitle, e.BasicSalary, e.City, e.Email
    FROM Employees e
    JOIN Departments d ON e.DepartmentID=d.DepartmentID
    JOIN Jobs j ON e.JobID=j.JobID
    WHERE e.FirstName LIKE '%' + @Name + '%' OR e.LastName LIKE '%' + @Name + '%';
END
GO

CREATE VIEW vwTopPaidEmployees
AS
SELECT EmployeeID, FirstName, LastName, BasicSalary
FROM Employees
ORDER BY BasicSalary DESC
OFFSET 0 ROWS FETCH NEXT 10 ROWS ONLY;
GO

CREATE VIEW vwDepartmentSalary
AS
SELECT d.DepartmentName, COUNT(*) NumberOfEmployees, AVG(e.BasicSalary) AverageSalary, MIN(e.BasicSalary) MinimumSalary, MAX(e.BasicSalary) MaximumSalary, SUM(e.BasicSalary) TotalSalary
FROM Employees e
JOIN Departments d ON e.DepartmentID=d.DepartmentID
GROUP BY d.DepartmentName;
GO

CREATE VIEW vwEmployeesWithoutTraining
AS
SELECT e.EmployeeID, e.FirstName, e.LastName
FROM Employees e
LEFT JOIN EmployeeTraining t ON e.EmployeeID=t.EmployeeID
WHERE t.EmployeeID IS NULL;
GO

CREATE VIEW vwCurrentLeaves
AS
SELECT e.FirstName, e.LastName, l.StartDate, l.EndDate, lt.LeaveTypeName
FROM EmployeeLeaves l
JOIN Employees e ON l.EmployeeID=e.EmployeeID
JOIN LeaveTypes lt ON l.LeaveTypeID=lt.LeaveTypeID
WHERE GETDATE() BETWEEN l.StartDate AND l.EndDate;
GO

CREATE VIEW vwEmployeeTrainingSummary
AS
SELECT e.EmployeeID, e.FirstName, e.LastName, COUNT(t.TrainingID) AS TotalCourses
FROM Employees e
LEFT JOIN EmployeeTraining t ON e.EmployeeID = t.EmployeeID
GROUP BY e.EmployeeID, e.FirstName, e.LastName;
GO

CREATE VIEW vwExecutiveDashboard
AS
SELECT 
(SELECT COUNT(*) FROM Employees) AS TotalEmployees,
(SELECT COUNT(*) FROM Departments) AS TotalDepartments,
(SELECT COUNT(*) FROM Projects) AS TotalProjects,
(SELECT COUNT(*) FROM TrainingCourses) AS TotalCourses,
(SELECT COUNT(*) FROM EmployeeLeaves) AS TotalLeaves,
(SELECT COUNT(*) FROM Attendance) AS TotalAttendance,
(SELECT SUM(BasicSalary) FROM Employees) AS TotalBasicSalary,
(SELECT AVG(BasicSalary) FROM Employees) AS AverageSalary;
GO

CREATE TABLE SalaryAudit
(
    AuditID INT IDENTITY(1,1) PRIMARY KEY,
    EmployeeID INT NOT NULL,
    OldSalary DECIMAL(10,2),
    NewSalary DECIMAL(10,2),
    ChangedDate DATETIME DEFAULT GETDATE(),
    ChangedBy SYSNAME DEFAULT SUSER_SNAME()
);
GO

CREATE TRIGGER trg_SalaryAudit
ON Employees
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    INSERT INTO SalaryAudit (EmployeeID, OldSalary, NewSalary)
    SELECT d.EmployeeID, d.BasicSalary, i.BasicSalary
    FROM deleted d
    JOIN inserted i ON d.EmployeeID = i.EmployeeID
    WHERE d.BasicSalary <> i.BasicSalary;
END;
GO
