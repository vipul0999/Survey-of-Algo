\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{wksheet}[Latex Educational Worksheet Template]

\LoadClass{article}
\RequirePackage[letterpaper,margin=0.75in, headheight=3ex,headsep=2ex,foot=1em]{geometry}
\RequirePackage{fancyhdr}

\newcommand{\@class}{Class}
\newcommand{\class}[1]{\renewcommand{\@class}{#1}}
\newcommand{\@topic}{Worksheet Topic}
\newcommand{\topic}[1]{\renewcommand{\@topic}{#1}}

\newcommand{\@name}{Your Name}
\newcommand{\studentname}[1]{\renewcommand{\@name}{#1}}
\newcommand{\@sec}{Section}
\newcommand{\studentsec}[1]{\renewcommand{\@sec}{#1}}

\fancyhf{} % sets both header and footer to nothing
\renewcommand{\headrulewidth}{0pt}

\lhead{\@class\\%
	\@topic}

\rhead {Name:\underline{\makebox[8cm][c]{\@name}}\\
Section:\underline{\makebox[5cm][c]{\@sec}}}
\pagestyle{empty}

\renewcommand{\maketitle} { \thispagestyle{fancy}}

