<#
.SYNOPSIS
PowerShell runner for standalone skill repository pmg-pricing-packaging-tier-design.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pmg-pricing-packaging-tier-design'
)

$ErrorActionPreference = 'Stop'
$SkillId = '261'
$SkillSlug = 'pmg-pricing-packaging-tier-design'
$RepoUrl = 'https://github.com/vbc-official/pmg-pricing-packaging-tier-design.git'

$RequiredInputs = @(
    @{ Field = 'Customer Segments & Personas'; Detail = 'Distinct buyer types (e.g., solo creator, SMB team, enterprise IT) and their willingness to pay.' },
    @{ Field = 'Feature & Cost Inventory'; Detail = 'List of capabilities, unit COGS (e.g., AI tokens, storage, compute), and support intensity.' },
    @{ Field = 'Current Pricing & Conversion Data'; Detail = 'Existing tier distribution, upgrade triggers, ARPU, and churn/downgrade reasons (if applicable).' },
    @{ Field = 'Competitive Benchmarks'; Detail = 'How top 2 to 3 alternatives price and package similar value.' }
)
$Checklist = @(
    'Value metric evaluation matrix with unit-economics and gross-margin check.',
    '3-to-4 tier packaging table mapping personas, limits, and gated capabilities.',
    'In-app paywall and upgrade trigger UX specification.',
    'Existing-customer migration, grandfathering, and communication plan.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Designing SaaS Pricing Tiers, Value Metrics, and Paywalls'
            Category = 'Product Management & Agile'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
