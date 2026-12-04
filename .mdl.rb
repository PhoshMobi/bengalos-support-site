all

rule 'MD007', :indent => 2

rule 'MD013', :line_length => 1000, :ignore_code_blocks => true
rule 'MD033', :allowed_elements => "div,figure"

# Allow for same headers under different nesting
rule 'MD024', :allow_different_nesting => true

# We always have metadata at the top
exclude_rule 'MD041'

# Our top level headers come from the metadata
exclude_rule 'MD002'
