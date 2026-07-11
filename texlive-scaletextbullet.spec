%global tl_name scaletextbullet
%global tl_revision 77949

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.0.5
Release:	%{tl_revision}.1
Summary:	Resize the \textbullet without changing its vertical center
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/scaletextbullet
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/scaletextbullet.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/scaletextbullet.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package enables the user to resize the \textbullet without moving
its vertical center. This process is not fully automated -- the user
must use \settextbulletfactor to set the \textbullet factor to the
correct value to display the resized \textbullet at the correct height.

